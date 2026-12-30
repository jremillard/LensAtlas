# Zoom lens, 8 elements, 25.61 to 48.8 mm, f/4.06 to 5.6

- lens: US5668668A/embodiment-16
- source: US5668668A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.61 to 48.8
- f_number: 4.06 to 5.6
- half_field_deg: 41.41 to 31.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 8
elements and one aspheric surface. The focal length is 25.61 to 48.8 mm at f/4.06 to 5.6, with a
half field of 41.41 to 31.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d17 |
|---|---|---|---|---|---|---|
| 1 | 25.61 | 4.06 | 41.41 | 25.03527 | 4.90539 | 45.450656 |
| 2 | 35 | 4.69 | 31.925 | 11.75045 | 4.45554 | 54.897538 |
| 3 | 48.8 | 5.6 | not given | 1.6116 | 3.80098 | 68.643153 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.0036 | 2.6507 | 1.6935 / 53.8 | element 1 |
| 2 | 15.3447 | 5.85 | air | asphere |
| 3 | 36.9646 | 2.3412 | 1.78797 / 47.5 | element 2 |
| 4 | 24.6442 | 4.4493 | air |  |
| 5 | 23.7865 | 4.0233 | 1.73038 / 25.5 | element 3 |
| 6 | 42.9447 | d6 | air |  |
| 7 | 146.1275 | 2.1985 | 1.49782 / 82.5 | element 4 |
| 8 | -41.3538 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 22.8142 | 5 | 1.58267 / 46.4 | element 5 |
| 11 | -43.2776 | 0.9 | air |  |
| 12 | -25.4294 | 8 | 1.75692 / 31.6 | element 6 |
| 13 | 28.8306 | 1.75 | air |  |
| 14 | -50.2391 | 2.7159 | 1.59319 / 67.9 | element 7 |
| 15 | -17.9559 | 1.1 | air |  |
| 16 | -65.7206 | 2.0333 | 1.49782 / 82.5 | element 8 |
| 17 | -30.7708 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4129 | -7.3809E-10 | 3.5998E-14 | -4.7697E-12 | 1.85E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.61 | mm | 0.102 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
