# Printer lens, 4 elements, 129 mm, f/10.5

- lens: US5808815A/embodiment
- source: US5808815A
- example: Table 1 in text.md
- type: enlarging lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 129
- f_number: 10.5
- half_field_deg: 12.9
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for photographic printers by Eastman Kodak Company from the patent "Lens system". It copies
between paper and film and makes the picture twice as large or half as large. The two thick lenses
at the back are identical, one of them turned around. They are bent so strongly that they flatten
the field, and the whole lens is only 18 mm long, 14 percent of its focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 374 from surface 1.
- Stop: surface 5, diameter 12.1.
- Field: image heights up to 46.11.
- Image plane: at the paraxial image of the object. The patent prints 184 mm.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 346.194 | 4.163 | 1.691 / 54.7 | element 1 |
| 2 | -34.7582 | 1.5 | air |  |
| 3 | -35.1825 | 1 | 1.755 / 27.6 | element 2 |
| 4 | -91.8203 | 0.1 | air |  |
| 5 | infinity | 1.678 | air | stop |
| 6 | -17.7845 | 4.657 | 1.683 / 44.7 | element 3 |
| 7 | -20.001 | 0.599 | air |  |
| 8 | 20.001 | 4.657 | 1.683 / 44.7 | element 4 |
| 9 | 17.7845 | 184.192 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 129 | mm | 0.516 | printed | Table 1 in text.md |
| bi | paraxial image distance from the last surface | object 374 in front of surface 1 | 184 | mm | 0.6 | printed | table 1 and text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for the direction from the paper (object, 374 mm away) to the film, half size. In a
  printer the light goes the other way.
- The F-number 10.5 is on the image side, for the finite distances: with the stop of 12.10 mm the
  cone at the image is about f/16; in the table F/10.5 is the F-number of a far object.
- The indices are printed with three decimals.
- The table was read by an AI from the text of the patent and traced before it was taken.
