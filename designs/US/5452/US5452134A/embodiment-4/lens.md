# Zoom lens, 7 elements, 36 to 77.6 mm, f/3.9 to 5.75

- lens: US5452134A/embodiment-4
- source: US5452134A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.6
- f_number: 3.9 to 5.75
- half_field_deg: 32.1 to 15.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of two-unit construction". It has 7
elements and one aspheric surface. The focal length is 36 to 77.6 mm at f/3.9 to 5.75, with a half
field of 32.1 to 15.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 1 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 |
|---|---|---|---|---|---|
| 1 | 36 | 3.9 | 32.1 | 26.37475 | 46.7185 |
| 2 | not given | not given | not given | 13.12126 | 57.072084 |
| 3 | 77.6 | 5.75 | 15.45 | 0.99988 | 77.48311 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.9956 | 1.6 | 1.772789 / 49.45 | element 1 |
| 2 | 19.1 | 0.06 | 1.49712 / 55.86 | element 2, asphere |
| 3 | 18.5101 | 7.6 | air |  |
| 4 | 23.4458 | 2.5 | 1.860741 / 23.01 | element 3 |
| 5 | 30.723 | d5 | air |  |
| 6 | 26.7554 | 3.25 | 1.58913 / 61.09 | element 4 |
| 7 | -90.4215 | 1.5 | air |  |
| 8 | 19.2914 | 5.2 | 1.5168 / 64.1 | element 5 |
| 9 | 156.1833 | 0.75 | air |  |
| 10 | -53.4296 | 3.4 | 1.7552 / 27.61 | element 6 |
| 11 | 17.9342 | 2.1 | air |  |
| 12 | -348.0171 | 2.45 | 1.68893 / 31.08 | element 7 |
| 13 | -26.3312 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -5.3671E-06 | 1.5821E-08 | -1.8315E-10 | 7.7828E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 46.71849 | mm | 0.187 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 77.48297 | mm | 0.31 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.5 in front of the fourth lens.
- The patent also prints spaces for a medium position without its focal length: d5 = 13.12126, back
  focus 57.07205. They give a focal length of 50.0 mm.
- The patent prints no focal length for position 2.
