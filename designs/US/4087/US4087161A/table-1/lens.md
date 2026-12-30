# Camera lens, 5 elements, 50 mm, f/2

- lens: US4087161A/table-1
- source: US4087161A
- example: Table 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 2
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Vivitar Corporation from the patent "Lens". It has 5 elements with spherical
surfaces only. The focal length is 50 mm at f/2, with a half field of 23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.337 | 3.334 | 1.697 / 55.5 | element 1 |
| 2 | -287.04 | 0.2 | air |  |
| 3 | 30.166 | 8.545 | 1.697 / 55.5 | element 2 |
| 4 | 30.948 | 6.296 | air |  |
| 5 | -30.318 | 2.227 | 1.847 / 23.8 | element 3 |
| 6 | 49.594 | 1.817 | air |  |
| 7 | -82.027 | 9 | 1.804 / 46.5 | element 4 |
| 8 | -37.206 | 0.2 | air |  |
| 9 | 126.618 | 4.602 | 1.804 / 46.5 | element 5 |
| 10 | -38.708 | 39.043 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.65 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 39.043 | mm | 0.3 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives a focal length of 50.56 mm; the patent prints 50. The printed back focal length
  follows to 0.1 %, and the light is sharp. So the 50 mm are doubtful or a round number.
- The table lost the space between surfaces 2 and 3 in one line; the claim prints 0.200 for it.
- The stop lies between elements 2 and 3. The patent prints no distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
