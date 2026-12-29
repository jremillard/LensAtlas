# Zoom lens, 6 elements, 36.167 to 68.441 mm, f/4.1 to 7.7

- lens: US5479295A/embodiment-1
- source: US5479295A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.167 to 68.441
- f_number: 4.1 to 7.7
- half_field_deg: 30.3 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 6 elements and one
aspheric surface. The focal length is 36.167 to 68.441 mm at f/4.1 to 7.7, with a half field of 30.3
to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 36.1672 | 4.1 | 30.3 | 11.2227 | 10.04338 |
| 2 | 50.2322 | 5.6 | 23.1 | 5.9937 | 24.10562 |
| 3 | 68.4409 | 7.7 | 17.5 | 2.4164 | 42.31646 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.409 | 2.01 | 1.74443 / 49.5 | element 1 |
| 2 | 28.4086 | 1.26 | air |  |
| 3 | -17.501 | 2.01 | 1.744 / 45 | element 2 |
| 4 | 12.7641 | 5.27 | 1.48749 / 70.4 | element 3 |
| 5 | -17.6935 | 0.13 | air |  |
| 6 | 32.7137 | 2.64 | 1.51835 / 60.2 | element 4 |
| 7 | -19.9866 | 2 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -42.6036 | 3.14 | 1.81474 / 37 | element 5, asphere |
| 10 | -22.599 | 3.89 | air |  |
| 11 | -11.0016 | 1.51 | 1.77279 / 49.5 | element 6 |
| 12 | -70.6084 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -3.675 | 2.483E-05 | 4.534E-07 | -4.302E-09 | 4.078E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1672 | mm | 0.145 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50.2322 | mm | 0.201 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 68.4409 | mm | 0.274 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.037 | mm | 0.0401 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.0889 | mm | 0.0964 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.2806 | mm | 0.169 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the patent does not say what its k means. As 1 + K it gives a spot in the tele position 3
  to 5 times smaller, so it is read that way.
