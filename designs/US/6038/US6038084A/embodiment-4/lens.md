# Zoom lens, 14 elements, 4.1 to 27.5 mm, f/2.87

- lens: US6038084A/embodiment-4
- source: US6038084A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 27.5
- f_number: 2.87
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 14 elements and 3
aspheric surfaces. The focal length is 4.1 to 27.5 mm at f/2.87. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d10 | d16 | d21 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.1 | 2.87 | not given | 13.751 | 14.112 | 1.145 | 1.9 | 0.5 | 1.334257 |
| 2 | 11 | 2.87 | not given | 3.63 | 3.221 | 1.202 | 0.6 | 8.876 | 1.459202 |
| 3 | 27.5 | 2.87 | not given | 0.1 | 0.1 | 1.539 | 0.1 | 27.194 | 2.245447 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.797 | 0.6 | 1.78268 / 23.1 | element 1 |
| 2 | 9.566 | 3.472 | air |  |
| 3 | 16.781 | 3.47 | 1.85 / 40.04 | element 2, asphere |
| 4 | 308.95 | 0.397 | air |  |
| 5 | -45.223 | 0.6 | 1.48749 / 70.44 | element 3, asphere |
| 6 | 6.978 | 5.056 | air |  |
| 7 | -9.845 | 0.6 | 1.48749 / 70.44 | element 4 |
| 8 | 23.45 | 1.133 | 1.7985 / 22.6 | element 5 |
| 9 | -139.104 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 10.581 | 1 | 1.84875 / 31.91 | element 6 |
| 12 | 8.286 | 2.625 | 1.67616 / 54.67 | element 7 |
| 13 | -104.241 | 0.135 | air |  |
| 14 | 9.322 | 1.786 | 1.48749 / 70.44 | element 8 |
| 15 | 59.599 | 0.15 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | 202.555 | 1.268 | 1.48943 / 70.15 | element 9 |
| 18 | -13.102 | 0.6 | 1.8484 / 30.12 | element 10 |
| 19 | 70.775 | 0.685 | air |  |
| 20 | -18.69 | 0.6 | 1.84852 / 30.75 | element 11 |
| 21 | 18.364 | d21 | air |  |
| 22 | 9.94 | 2.022 | 1.48749 / 70.44 | element 12, asphere |
| 23 | -12.666 | 2.2 | air |  |
| 24 | 86.8 | 1.132 | 1.741 / 24.64 | element 13 |
| 25 | -17.065 | 0.633 | air |  |
| 26 | -8.788 | 0.6 | 1.84888 / 32.59 | element 14 |
| 27 | -14.767 | d27 | air |  |
| 28 | infinity | 3.7 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.8009E-05 | -7.444E-07 | 1.5143E-08 | -1.7749E-10 | 1.742E-12 |
| 5 | 0 | 1.1623E-04 | 2.8904E-06 | -6.456E-08 | 3.5226E-10 | 0 |
| 22 | 0 | -7.262E-04 | 4.9589E-06 | -2.7755E-08 | -2.5643E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 27.5 | mm | 0.11 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 11.1139), `f_3`
  (calculated 28.3067). The patent prints spaces for this position that do not give them.
