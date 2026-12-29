# Lithography lens, two times smaller, 30.5 mm

- lens: US5103342A/embodiment-3
- source: US5103342A
- example: Embodiment 3, Table 5A, in text.md
- type: lithography, lenses
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.494
- f_number: not given
- half_field_deg: 9.1
- magnification: -0.5
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Dainippon Screen that copies the pattern of a mask onto a wafer, at half the size. One
plane plate in the middle is swapped: with a cemented pair of glasses the lens is sharp in the light
that is used to line up the mask, with a single plate in the light of the exposure. The table has
the cemented pair (first structure).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 51.4266 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/5.6 for drawings.
- Half field: 9.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.91552 | 2.292062 | 1.74400 / 44.8 | element 1 |
| 2 | -381.41801 | 2.233704 | air |  |
| 3 | 12.2896 | 2.223651 | 1.74400 / 44.8 | element 2 |
| 4 | -98.01945 | 0.097696 | air |  |
| 5 | -65.59137 | 3.888889 | 1.75520 / 27.5 | element 3 |
| 6 | 7.9212 | 0.28315 | air |  |
| 7 | infinity | 2.040326 | air | stop |
| 8 | infinity | 0.972222 | 1.78472 / 25.7 | element 4 |
| 9 | -84.49344 | 0.444444 | 1.78800 / 47.4 | element 5 |
| 10 | infinity | 4.409125 | air |  |
| 11 | -5.99319 | 3.712611 | 1.75520 / 27.5 | element 6 |
| 12 | -86.28751 | 0.048162 | air |  |
| 13 | -71.18235 | 2.143318 | 1.69350 / 53.2 | element 7 |
| 14 | -10.94487 | 0.027778 | air |  |
| 15 | -226.45067 | 1.809814 | 1.74400 / 44.8 | element 8 |
| 16 | -17.83232 | 0.339249 | air |  |
| 17 | 41.06543 | 3.888889 | 1.74400 / 44.8 | element 9 |
| 18 | -86.74715 | 17.7977 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.494 | mm | 0.12 | printed | below Table 5A in text.md |
| iod | distance from object to image | object at 51.4266 mm | 100.00 | mm | 0.4 | printed | below Table 5A in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent during the second check.
- Object distance: calculated from the printed magnification 0.5, like the distance of the image.
  The patent prints it without a sign; the image is real, so it is upside down.
- The second structure (Table 5B) has a plane plate of one glass instead of the cemented pair and is
  the same for the d line otherwise.
