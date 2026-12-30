# Camera lens, 4 elements, 75.429 mm, f/4.5

- lens: US4688906A/lens-table-1
- source: US4688906A
- example: Lens table 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75.429
- f_number: 4.5
- half_field_deg: 20.748
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Capitol Records from the patent "Three dimensional reflex lens systems". It has 4
elements with spherical surfaces only. The focal length is 75.429 mm at f/4.5, with a half field of
20.748 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.489 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.748 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.478 | 1.79 | 1.8807 / 41.01 | element 1 |
| 2 | 17.353 | 3.446 | air |  |
| 3 | 22.336 | 6.325 | 1.6398 / 34.61 | element 2 |
| 4 | -85.906 | 7.083 | air |  |
| 5 | -26.517 | 2.983 | 1.8467 / 23.83 | element 3 |
| 6 | 89.515 | 1.295 | air |  |
| 7 | -166.785 | 6.325 | 1.8807 / 41.01 | element 4 |
| 8 | -21.589 | 86.09 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75.429 | mm | 0.302 | printed | Lens table 1 in text.md |
| bf | paraxial focus from the last surface |  | 86.09 | mm | 0.452574 | printed | Lens table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is listed in millimeters for the 65 mm film format. The patent prints it a second time
  for a focal length of 100.
- Misprint corrected: the thickness of the last element is printed as 5.325 and taken as 6.325. The
  printed total length (29.250), the second table (8.39 for a focal length of 100), focal length and
  back focus then follow. The second table has d4 as 22.42; 9.39 is meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
