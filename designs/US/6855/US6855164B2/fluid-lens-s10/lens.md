# Eye with an artificial lens of two liquids that focuses near when the head looks down (S10)

- lens: US6855164B2/fluid-lens-s10
- source: US6855164B2
- example: Table 2, lens S10, in text.md
- type: eye with artificial lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.589
- reading: AI

## Description

An artificial eye lens that is filled with two liquids which do not mix, here potassium chloride in
water and silicone oil. When the eye looks ahead, light passes only the lower liquid. When it looks
down, the lighter liquid moves behind the other and adds power for reading. This is the state for
reading at 250 mm, looking straight down.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 589 nm.

## System

- Object at a distance of 250 from surface 1.
- Stop: surface 3.
- Aperture: 1.5 mm diameter at the stop.
- Field: not given in the text.
- Image: surface 6, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8 | 0.55 | 1.3771 / 55 | cornea, front |
| 2 | 6.5 | 3.05 | 1.3374 / 55 | cornea, back; the pupil lies at the front of the lens |
| 3 | 1.875 | 0.79 | 1.36035 | artificial lens, front, stop; lower liquid |
| 4 | infinity | 0.79 | 1.39908 | surface between the liquids |
| 5 | -6.82 | 19.63171 | 1.336 / 55 | artificial lens, back; to the retina, vitreous |
| 6 | infinity |  |  | image |

Materials are index / Abbe number, or the index alone. The text assumes an Abbe number of 55 for all
natural materials.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| length | length of the eye from the cornea to the retina |  | 24.2 | mm | 0.8 | printed | Table 1, length kept constant |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has the lens thickness 1.58 only. The surface between the liquids is put in the middle;
  its place hardly changes the focus.
- For looking ahead at 10 m, the whole lens is filled with the lower liquid. Both states then have
  the same focus within 0.1 mm, which shows that index numbers, radii and thickness are right.
- The text keeps the length of the eye constant, but the focus lies 0.3 to 0.6 mm behind the 20.6 mm
  from lens front to retina of Table 1. The last thickness is therefore the calculated focus.
- The text says that the models were calculated for a small pupil of 1.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
