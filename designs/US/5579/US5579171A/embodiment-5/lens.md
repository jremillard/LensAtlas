# Zoom lens, 14 elements, 36 to 103 mm, f/3.5 to 4.5

- lens: US5579171A/embodiment-5
- source: US5579171A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36 to 103
- f_number: 3.5 to 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens equipped with the image stabilizing
function". It has 14 elements and one aspheric surface. The focal length is 36 to 103 mm at f/3.5 to
4.5. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d22 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.5 | not given | 2.2259 | 14.4025 | 3.0662 | 41.084643 |
| 2 | 103 | 4.5 | not given | 23.2943 | 2.0142 | 1.1565 | 59.099911 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.52216 / 58.8 |  |
| 2 | infinity | 0.8 | air |  |
| 3 | 110.4865 | 1.5 | 1.860741 / 23.01 | element 1 |
| 4 | 57.284 | 8 | 1.518601 / 69.98 | element 2 |
| 5 | -131.9844 | 0.1 | air |  |
| 6 | 33.7652 | 3.8 | 1.651599 / 58.5 | element 3 |
| 7 | 56.511 | d7 | air |  |
| 8 | 52.5915 | 0.03 | 1.49712 / 56.34 | element 4, asphere |
| 9 | 53.989 | 1.47 | 1.670249 / 57.53 | element 5 |
| 10 | 12.7492 | 5.1 | air |  |
| 11 | -25.4131 | 1.1 | 1.748099 / 52.3 | element 6 |
| 12 | 33.344 | 2.3 | 1.860741 / 23.01 | element 7 |
| 13 | 165.5122 | 0.1 | air |  |
| 14 | 26.8066 | 1.9 | 1.804581 / 25.5 | element 8 |
| 15 | 49.1895 | d15 | air |  |
| 16 | infinity | 1 | air |  |
| 17 | 47.9463 | 3.5 | 1.518601 / 69.98 | element 9 |
| 18 | -40.6059 | 0.1 | air |  |
| 19 | 20.877 | 6.2 | 1.50137 / 56.41 | element 10 |
| 20 | -21.796 | 3 | 1.80384 / 33.89 | element 11 |
| 21 | 64.2939 | 5.6 | air |  |
| 22 | infinity | d22 | air |  |
| 23 | -2621.4777 | 4.5 | 1.65844 / 50.84 | element 12 |
| 24 | -23.2791 | 0.1 | air |  |
| 25 | 77.4828 | 3.3 | 1.622801 / 57.03 | element 13 |
| 26 | -53.6723 | 2.4 | air |  |
| 27 | -19.2976 | 1.2 | 1.79631 / 40.9 | element 14 |
| 28 | -219.1863 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.962E-06 | -8.283E-08 | 4.416E-10 | -1.612E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.0847 | mm | 0.164 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 103 | mm | 0.412 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 59.1 | mm | 0.236 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
