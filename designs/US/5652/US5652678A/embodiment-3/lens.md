# Zoom lens, 7 elements, 36.1 to 77.6 mm, f/3.76 to 5.74

- lens: US5652678A/embodiment-3
- source: US5652678A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.1 to 77.6
- f_number: 3.76 to 5.74
- half_field_deg: 32.01 to 15.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with function for reducing
vibration". It has 7 elements and one aspheric surface. The focal length is 36.1 to 77.6 mm at
f/3.76 to 5.74, with a half field of 32.01 to 15.44 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 |
|---|---|---|---|---|---|
| 1 | 36.1 | 3.76 | 32.01 | 26.284 | 46.833314 |
| 2 | 77.6 | 5.74 | 15.44 | 0.992 | 77.5841 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.614 | 1.6 | 1.77279 | element 1 |
| 2 | 19.099 | 0.07 | 1.49712 | element 2 |
| 3 | 18.609 | 7.6 | air | asphere |
| 4 | 23.638 | 2.5 | 1.86074 | element 3 |
| 5 | 31.182 | d5 | air |  |
| 6 | 26.732 | 3.25 | 1.58913 | element 4 |
| 7 | -90.747 | 1.5 | air |  |
| 8 | 19.302 | 5.2 | 1.5168 | element 5 |
| 9 | 157.069 | 0.75 | air |  |
| 10 | -53.429 | 3.4 | 1.7552 | element 6 |
| 11 | 17.93 | 2.1 | air |  |
| 12 | -357.871 | 2.45 | 1.68893 | element 7 |
| 13 | -26.419 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.296E-06 | 1.423E-08 | -1.732E-10 | 7.189E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.829 | mm | 0.187 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 77.572 | mm | 0.31 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the stop in the second lens group, without a distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
