# Wide-angle projection lens with even light, 48.2 mm, F/3

- lens: US5200861A/table-5
- source: US5200861A
- example: Table 5, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.2
- f_number: 3.0
- half_field_deg: 40.0
- wavelength_um: 0.54607
- reading: AI

## Description

A wide-angle lens by U.S. Precision Lens, from the patent "Lens systems". It copies a picture, for
example of a small liquid crystal display, on a large screen, or the other way round. Two bent
lenses with their hollow sides towards each other stand on both sides of the stop, and stronger
lenses follow. On the short side all beams come in straight (telecentric), as such displays need it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.3785 | 9.5508 | 1.49378 / 56.95 | asphere |
| 2 | 12.9715 | 7.8392 | air | asphere |
| 3 | infinity | 12.936 | air | stop |
| 4 | -14.7852 | 9.5508 | 1.49378 / 56.95 | asphere |
| 5 | -19.1575 | 2 | air | asphere |
| 6 | 161.644 | 21 | 1.81100 / 40.10 |  |
| 7 | -70.857 | 14.6467 | air |  |
| 8 | 226.3368 | 12 | 1.49378 / 56.95 | asphere |
| 9 | -70.4748 | 30.542 | air |  |
| 10 | infinity | 7.5 | 1.52458 / 59.20 |  |
| 11 | infinity | 0.0001 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.4319E-07 | -1.7626E-09 | -4.6642E-10 | 4.5028E-12 | -1.6393E-14 | 1.8773E-17 |
| 2 | 0 | -7.6937E-06 | -2.8057E-08 | -9.13E-10 | 9.5135E-12 | -1.5166E-14 | -3.1014E-16 |
| 4 | 0 | -7.4018E-06 | -9.7035E-08 | 6.3968E-10 | -1.1683E-11 | -6.8868E-15 | 2.2915E-16 |
| 5 | 0 | -3.9284E-06 | -3.0285E-08 | 4.7568E-10 | -4.4044E-12 | 1.5896E-14 | -2.4403E-17 |
| 8 | 0 | -1.7259E-06 | -7.847E-10 | 1.0852E-13 | 1.0731E-16 | 1.2067E-20 | -5.7939E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.2 | mm | 0.0964 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4: the patent prints the radius -29.1575. With it the focal length is 64.7 mm. With
  -19.1575 it is 48.2 mm as printed, and the second lens has the focal length -472.1 mm of Table 16.
  So one digit is wrong in the print, and -19.1575 is used here.
- Stop: Table 17 prints its distance from surface 1, 17.39 mm.
- The last plate is part of the display or tube.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
