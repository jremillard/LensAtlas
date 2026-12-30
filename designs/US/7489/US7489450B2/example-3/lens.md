# Zoom lens, 12 elements, 6.25 to 16.49 mm, f/2.85 to 4.82

- lens: US7489450B2/example-3
- source: US7489450B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.25 to 16.49
- f_number: 2.85 to 4.82
- half_field_deg: 60.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Lens unit and an image-sensing
apparatus therewith". It has 12 elements and 5 aspheric surfaces. The focal length is 6.25 to 16.49
mm at f/2.85 to 4.82, with a half field of 60.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d17 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 6.25 | 2.85 | 60.546 | 16.944 | 1.974 | 2.945 | 1.999135 |
| 2 | 11.67 | 3.9 | not given | 5.84 | 11.027 | 2.285 | 2.000986 |
| 3 | 16.49 | 4.82 | not given | 2.034 | 18.46 | 1.808 | 2.000983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.95 | 0.9 | 1.58913 / 61.25 | element 1 |
| 2 | 7.098 | 2.764 | air | asphere |
| 3 | infinity | 10.5 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.652 | air |  |
| 5 | -66.639 | 0.7 | 1.6968 / 55.46 | element 2 |
| 6 | 9.369 | 0.01 | 1.514 / 42.83 | element 3 |
| 7 | 9.369 | 1.875 | 1.834 / 37.34 | element 4 |
| 8 | 156.211 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 9.697 | 1.597 | 1.6968 / 55.46 | element 5 |
| 11 | 29.446 | 0.213 | air |  |
| 12 | 11.869 | 2.354 | 1.6968 / 55.46 | element 6 |
| 13 | -26.453 | 0.01 | 1.514 / 42.83 | element 7 |
| 14 | -26.453 | 1.153 | 1.71736 / 29.5 | element 8 |
| 15 | 9.677 | 0.751 | air |  |
| 16 | -22.251 | 1.5 | 1.53048 / 55.72 | element 9, asphere |
| 17 | -11.317 | d17 | air | asphere |
| 18 | -13.899 | 0.8 | 1.58144 / 40.89 | element 10 |
| 19 | 50.362 | 0.436 | air |  |
| 20 | 14.525 | 3.418 | 1.53048 / 55.72 | element 11, asphere |
| 21 | -10.353 | d21 | air | asphere |
| 22 | 161.285 | 0.8 | 1.48749 / 70.44 | element 12 |
| 23 | 32.008 | 3.308 | air |  |
| 24 | infinity | 1.54 | 1.54426 / 69.6 |  |
| 25 | infinity | 0.904 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.4967124E-04 | -2.544778E-06 | -2.4656283E-08 | -1.6296314E-10 | -3.1062252E-11 |
| 16 | 0 | -6.9818716E-04 | 1.1453855E-05 | 1.8839051E-06 | -1.7295598E-08 | 0 |
| 17 | 0 | -1.0187125E-04 | 1.8855516E-05 | 1.1203563E-06 | 1.3935124E-08 | 0 |
| 20 | 0 | -7.6968006E-05 | -7.581839E-06 | 1.2331731E-06 | -6.7091373E-08 | 1.5156774E-09 |
| 21 | 0 | 2.5926412E-04 | -1.3520791E-05 | 1.6356402E-06 | -7.9696221E-08 | 1.6296689E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.25 | mm | 0.025 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 11.67 | mm | 0.0467 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.49 | mm | 0.066 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
