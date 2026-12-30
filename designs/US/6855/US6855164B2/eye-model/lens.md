# Schematic model of the human eye with spherical faces

- lens: US6855164B2/eye-model
- source: US6855164B2
- example: Table 1, in text.md
- type: model of the human eye
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.589
- reading: AI

## Description

A simple model of the human eye with spherical faces, the start for artificial lenses that are
filled with two liquids.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 589 nm.

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: 1.5 mm diameter at the stop.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.8 | 0.55 | 1.3771 / 55 | cornea, front |
| 2 | 6.5 | 3.05 | 1.3374 / 55 | cornea, back; the pupil lies at the front of the lens |
| 3 | 10.2 | 4 | 1.42 / 55 | eye lens, front, stop |
| 4 | -6 | 16.6 | 1.336 / 55 | eye lens, back; to the retina, vitreous |
| 5 | infinity |  |  | image |

Materials are index / Abbe number. The text assumes an Abbe number of 55 for all natural materials.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance from the last surface |  | 16.6 | mm | 0.07 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The retina is printed with a radius of -12.67, optimized. It is written here as a plane.
- The table also prints optimized values for the lens: radii 20.83 and -4.26, 16.80 to the retina.
  They give the same focus, 16.60 for a far object.
- The text says that the models were calculated for a small pupil of 1.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
