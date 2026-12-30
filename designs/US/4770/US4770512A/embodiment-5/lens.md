# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4770512A/embodiment-5
- source: US4770512A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio wide-angle
photographic lens system". It has 10 elements and one aspheric surface. The focal length is 100 mm
at f/1.4, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 242.7225 | 10.709 | 1.6228 / 57.06 | element 1 |
| 2 | 95.0823 | 44.6429 | air |  |
| 3 | 1269.4171 | 25.0188 | 1.6223 / 53.2 | element 2 |
| 4 | -272.5227 | 9.2857 | air |  |
| 5 | 344.7205 | 13.5714 | 1.80518 / 25.43 | element 3 |
| 6 | -1839.869 | 3.5714 | air |  |
| 7 | -466.1647 | 5.8929 | 1.66998 / 39.32 | element 4 |
| 8 | 103.5518 | 27.5433 | air |  |
| 9 | 92.8098 | 26.25 | 1.816 / 46.62 | element 5 |
| 10 | -241.6409 | 0.5532 | air |  |
| 11 | -735.4914 | 5.4714 | 1.58904 / 53.2 | element 6 |
| 12 | 129.798 | 14.0029 | air |  |
| 13 | infinity | 18.8214 | air | stop |
| 14 | -76.2543 | 8.2004 | 1.504 / 52 | element 7 |
| 15 | -97.1871 | 8.9286 | air | asphere |
| 16 | -80.7619 | 5.6336 | 1.84666 / 23.88 | element 8 |
| 17 | 268.1878 | 26.1268 | 1.7725 / 49.66 | element 9 |
| 18 | -90.0288 | 0.3571 | air |  |
| 19 | -15386.1909 | 18.6429 | 1.816 / 46.62 | element 10 |
| 20 | -116.8505 | 134.285831 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | 9.6182E-07 | 1.5558E-10 | 9.1534E-15 | 5.7286E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |
| f_I | focal length of the first lens group | surfaces 1 to 4 | -1816.485 | mm | 14.5 | printed | lens table of Embodiment 5 in text.md |
| f_In | focal length of its negative lens | surfaces 1 and 2 | -258.177 | mm | 2.07 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
