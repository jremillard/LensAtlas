# Zoom lens, 7 elements, 36.49 to 90 mm, f/5.2 to 12.8

- lens: US5995299A/embodiment-4
- source: US5995299A
- example: Fourth embodiment, TABLE 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.49 to 90
- f_number: 5.2 to 12.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact zoom lens system". It has
7 elements and 4 aspheric surfaces. The focal length is 36.49 to 90 mm at f/5.2 to 12.8. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d9 | d15 |
|---|---|---|---|---|
| 1 | 36.49 | 5.2 | 5.3867 | 8.4596 |
| 2 | 90 | 12.8 | 1.5 | 42.49 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.953 | 2 | 1.48749 / 70.44 | element 1, asphere |
| 2 | -25.839 | 0.1 | air |  |
| 3 | -20.073 | 2.59 | 1.883 / 40.8 | element 2, asphere |
| 4 | 9.899 | 0.43 | air |  |
| 5 | 45.122 | 1.7 | 1.497 / 81.61 | element 3 |
| 6 | -11.864 | 0.51 | air |  |
| 7 | -25.356 | 1.56 | 1.67741 / 32.21 | element 4 |
| 8 | -10.463 | 0.95 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | -10.875 | 1.95 | 1.67741 / 31.27 | element 5 |
| 11 | -6.493 | 1.18 | air | asphere |
| 12 | -6.427 | 0.78 | 1.883 / 40.8 | element 6, asphere |
| 13 | -13.044 | 4.3 | air |  |
| 14 | -7.312 | 0.8 | 1.883 / 40.8 | element 7 |
| 15 | -14.288 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.83362988 | 3.353893001E-04 | 2.741861592E-06 | -3.464217529E-08 | 2.783582871E-09 |
| 3 | 10.59619118 | -1.605292773E-05 | 5.825004555E-06 | 1.294941008E-07 | -1.864891919E-09 |
| 11 | -0.86621618 | 1.689435763E-04 | -1.901157908E-06 | -2.696571029E-08 | 2.820752272E-10 |
| 12 | -1.03604757 | 2.214599244E-04 | 3.340327583E-06 | 2.659042632E-08 | 4.467926866E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.49 | mm | 0.146 | printed | Fourth embodiment, TABLE 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.4596 | mm | 0.21894 | printed | Fourth embodiment, TABLE 7 in text.md |
| f_2 | focal length | position 2 | 90 | mm | 0.36 | printed | Fourth embodiment, TABLE 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 42.49 | mm | 0.54 | printed | Fourth embodiment, TABLE 7 in text.md |
| fg1 | focal length of the first lens group, surfaces 1 to 8 |  | 19.37 | mm | 0.155 | printed | TABLE 13 in text.md: f1/fw = 0.5308 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: calculated. The patent prints Ldw/fw and Ldw/LY in table 13; they give LY = 43.26 mm, the
  diagonal of 35 mm film. (The text calls LY the maximum image height.)
- The radius of surface 3 is printed as -30.07300. Used here: -20.073. It gives the focal length of
  the first group from table 13 (19.369 mm) and the printed focal lengths and back focal lengths.
- The flat surface in front of the variable space has no lens; it is probably the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
