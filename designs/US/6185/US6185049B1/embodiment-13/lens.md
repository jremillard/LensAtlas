# Zoom lens, 4 elements, 23.2 to 87.75 mm, f/5.65 to 10.75

- lens: US6185049B1/embodiment-13
- source: US6185049B1
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 87.75
- f_number: 5.65 to 10.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 4 elements and 4
aspheric surfaces. The focal length is 23.2 to 87.75 mm at f/5.65 to 10.75. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 23.2 | 5.65 | not given | 2.908 | 6.887 | 8.995196 |
| 2 | 65.8 | 9.68 | not given | 11.629 | 1.495 | 36.900846 |
| 3 | 87.75 | 10.75 | not given | 12.542 | 0.584 | 51.790045 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.533 | 0.8 | 1.80518 / 25.43 | element 1 |
| 2 | -57.285 | 0.1 | air |  |
| 3 | 11.922 | 1.4 | 1.48749 / 70.44 | element 2 |
| 4 | 195.545 | d4 | air |  |
| 5 | infinity | 1.522 | air | stop |
| 6 | -9.847 | 4.5 | 1.5251 / 56.38 | element 3, asphere |
| 7 | -5.141 | d7 | air | asphere |
| 8 | -21.163 | 0.9 | 1.7725 / 49.77 | element 4, asphere |
| 9 | 18.37 | d9 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.5548153E-03 | -5.0950737E-05 | -3.5299526E-06 | 7.2126983E-07 | -7.2830247E-08 |
| 7 | 0 | 3.6831005E-04 | -1.7662464E-05 | 1.4355904E-06 | -3.1505926E-08 | -6.2916163E-10 |
| 8 | 3.2628 | -8.6245886E-04 | -1.5505773E-06 | 6.503311E-07 | -1.1179784E-08 | 5.1342515E-11 |
| 9 | 0 | -1.1176524E-03 | 1.7180212E-05 | -1.0642119E-07 | -2.0781654E-10 | 3.2998343E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 65.8 | mm | 0.263 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 87.75 | mm | 0.351 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
