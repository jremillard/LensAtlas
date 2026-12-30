# Scanner lens for color originals, 6 elements, 26.6 mm, f/5

- lens: US9402012B2/example-3
- source: US9402012B2
- example: Example 3, Tables 7 and 8, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: 5
- half_field_deg: 29.82
- wavelength_um: 0.5461
- reading: AI

## Description

A lens by Ricoh that images one line of an original, 305 mm long, on a line sensor. The large
aspheric meniscus near the sensor flattens the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 258.67 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.127 | 1.2 | 1.69661 / 52.93 | element 1, asphere |
| 2 | 6.353 | 5.5 | 1.59732 / 67.37 | element 2 |
| 3 | 64.108 | 1.29 | air |  |
| 4 | infinity | 1.37 | air | stop |
| 5 | -64.068 | 1.9 | 1.81264 / 25.22 | element 3 |
| 6 | 11.156 | 5.5 | 1.85649 / 32.03 | element 4 |
| 7 | -29.81 | 2.5 | 1.59732 / 67.37 | element 5 |
| 8 | -20.223 | 7.01 | air |  |
| 9 | -8.592 | 4.5 | 1.53342 / 56.15 | element 6, asphere |
| 10 | -338.812 | 1 | air | asphere |
| 11 | infinity | 0.7 | 1.51825 / 63.93 | cover glass |
| 12 | infinity | 4.341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.27794E-05 | 6.65485E-08 | -3.84373E-09 | 2.94354E-11 |
| 9 | 0 | -2.64703E-04 | -4.56728E-07 | 8.50174E-08 | -1.09052E-09 |
| 10 | 0 | -2.88725E-04 | 1.97513E-06 | -8.81619E-09 | 1.29524E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_ratio | focal length of the last lens element divided by the focal length of the whole lens |  | -0.63 |  | 0.006 | printed | Table 9 in text.md: fr/f |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 7 prints a space of 0.10 between the contact glass and surface 3, which cannot be the
  distance to an original of this size, and no number for the back focus. The object distance is
  worked out from the printed angle of view (59.64 degrees) and object height (152.4 mm), measured
  from the entrance pupil. The space behind the cover glass is the paraxial image.
- The contact glass (3.2 mm of 1.51825 / 63.93, directly on the original) is left out. Surface 1
  here is surface 3 of the patent.
- The indices are at the e line.
- The focal length of the table is 26.57 mm, the magnification -0.1239. The patent prints neither.
- The table was read by an AI from the text of the patent and traced before it was taken.
