# Zoom lens, 6 elements, 36 to 77.6 mm, f/4.1 to 5.75

- lens: US5452134A/embodiment-2
- source: US5452134A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 77.6
- f_number: 4.1 to 5.75
- half_field_deg: 32.1 to 15.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens of two-unit construction". It has 6
elements and one aspheric surface. The focal length is 36 to 77.6 mm at f/4.1 to 5.75, with a half
field of 32.1 to 15.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 1 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 32.1 | 24.2859 | 45.29822 |
| 2 | not given | not given | not given | 12.12124 | 55.645997 |
| 3 | 77.6 | 5.75 | 15.4 | 0.99581 | 76.04566 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.0055 | 1.8 | 1.772789 / 49.45 | element 1 |
| 2 | 18.3572 | 6.7333 | air | asphere |
| 3 | 22.9642 | 2.1 | 1.860741 / 23.01 | element 2 |
| 4 | 31.0612 | d4 | air |  |
| 5 | 26.6262 | 3.1 | 1.58913 / 61.09 | element 3 |
| 6 | -77.2457 | 1.3 | air |  |
| 7 | 18.3947 | 5.2 | 1.5168 / 64.1 | element 4 |
| 8 | 150.8155 | 0.75 | air |  |
| 9 | -54.8703 | 3.4 | 1.7552 / 27.61 | element 5 |
| 10 | 16.9453 | 2.1 | air |  |
| 11 | -403.5986 | 2.45 | 1.68893 / 31.08 | element 6 |
| 12 | -26.759 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.7527E-06 | 2.1368E-08 | -1.9016E-10 | 2.0545E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.29808 | mm | 0.181 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.04525 | mm | 0.304 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it 0.3 in front of the fourth lens.
- The patent also prints spaces for a medium position without its focal length: d4 = 12.12124, back
  focus 55.64578. They give a focal length of 50.0 mm.
- The patent prints no focal length for position 2.
