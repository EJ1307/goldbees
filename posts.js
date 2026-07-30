const POSTS=`botanical-care|REPORT / 2026|Why botanical personal care is becoming the new shelf essential.|Ingredients, ritual and presentation are reshaping a strong lifestyle category.|botanical-soaps.png
field-guide|SOURCING NOTES|A buyer’s field guide to finding distinctive Indian botanicals.|How to turn a broad ingredient landscape into a focused retail edit.|botanicals.png
export-packaging|PACKAGING|What premium export packaging gets right before it ever leaves India.|Protection and perception should work together from the first packing decision.|home-ritual.png
private-label-brief|PRIVATE LABEL|How to turn a sharp product brief into a collection customers remember.|The best private-label collections begin with a clear customer and purpose.|botanical-soaps.png
botanical-provenance|BOTANICALS|From farm-grown ingredients to finished products with provenance.|Why a clear origin story makes a lifestyle product feel more considered.|botanicals.png
small-batch-soaps|PERSONAL CARE|Small-batch soaps and body care for elevated everyday rituals.|The quiet details that make body care feel special without being overdone.|botanical-soaps.png
home-gifting|HOME & GIFTING|How Indian craft can feel at home in a global lifestyle collection.|Useful objects become memorable when material, mood and merchandising align.|home-ritual.png
private-label-path|PRIVATE LABEL|The private-label path: from an idea to an export-ready order.|A practical sequence for moving from brief to a confident buying conversation.|botanical-soaps.png
product-development|PRODUCT DEVELOPMENT|Build a collection with a point of view.|How to make a seasonal edit or body-care range feel coherent from the start.|botanical-soaps.png
quality-finish|QUALITY & FINISH|The small details that help lifestyle goods hold up on the shelf.|Materials, fragrance, finish and presentation all shape buyer confidence.|home-ritual.png
export-support|EXPORT SUPPORT|A clear handover: what makes an export order easier to manage.|Information buyers need from selection through shipment readiness.|home-ritual.png
retail-shelf|RETAIL STRATEGY|How to build a lifestyle shelf that feels collected, not crowded.|Ways to create coherence across a cross-category retail offer.|home-ritual.png
gift-edit|GIFTING|The art of the gift edit: products that work across seasons.|Versatile goods can earn a lasting place in a gifting assortment.|home-ritual.png
scent-story|HOME FRAGRANCE|Making scent a clear part of the product story.|Build atmosphere without making a range difficult to explain.|home-ritual.png
material-matters|MATERIAL NOTES|Why natural materials continue to matter in premium lifestyle goods.|Texture and tactility can do more for a product than added decoration.|botanicals.png
indian-rituals|CULTURE & PRODUCT|Bringing Indian everyday rituals to a global customer.|Translate familiar practices into accessible lifestyle goods.|botanical-soaps.png
buyer-brief|BUYER BASICS|The buyer brief: seven details that make sourcing conversations better.|What to include in a first enquiry so selection begins with momentum.|botanicals.png
seasonal-edits|MERCHANDISING|Planning a seasonal edit without losing your core product story.|Refresh a range while keeping the parts customers already recognise.|home-ritual.png
wellness-objects|WELLNESS|Wellness objects that make ordinary moments feel intentional.|Useful details for bath, bedside and self-care rituals.|home-ritual.png
catalogue-edit|BUYER STRATEGY|Why a considered catalogue is more valuable than endless choice.|The commercial case for a tight, retail-ready selection.|botanicals.png
hospitality-gifting|HOSPITALITY|Creating welcome gifts and amenities with a sense of place.|Small lifestyle goods can make a stay feel more personal and memorable.|home-ritual.png
responsible-sourcing|SOURCING|Responsible sourcing begins with better questions.|Material, process and purpose can create a more enduring product offer.|botanicals.png
fragrance-gifting|GIFTING|Why home fragrance belongs in a modern gifting offer.|An aromatic object creates an immediate, memorable gesture.|home-ritual.png
retail-readiness|EXPORT READINESS|The checklist behind a retail-ready lifestyle product.|Details buyers should consider before a collection reaches the shelf.|botanical-soaps.png`.split('\n').map(r=>{let[id,category,title,dek,image]=r.split('|');return{id,category,title,dek,image}});
