# Zoom lens, 12 elements, 39.4 to 101.3 mm, f/4.66 to 6.4

- lens: US4854682A/embodiment-5
- source: US4854682A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.4 to 101.3
- f_number: 4.66 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high vari-focal ratio zoom lens
system". It has 12 elements and 2 aspheric surfaces. The focal length is 39.4 to 101.3 mm at f/4.66
to 6.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d21 | d25 |
|---|---|---|---|---|---|
| 1 | 39.4 | 4.66 | 1.412 | 16.526 | 10.05937 |
| 2 | 63 | not given | 9.647 | 8.291 | 25.46096 |
| 3 | 101.3 | 6.4 | 17.236 | 0.701 | 48.86055 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1072.3718 | 2.7999 | 1.834 / 37.16 | element 1 |
| 2 | 35.7628 | 1.3715 | air |  |
| 3 | 39.1536 | 5.0772 | 1.603 / 65.48 | element 2 |
| 4 | -146.4984 | 0.3388 | air |  |
| 5 | 33.6347 | 5 | 1.55671 / 58.68 | element 3 |
| 6 | -145.7942 | d6 | air |  |
| 7 | -34.4494 | 1.41 | 1.7725 / 49.66 | element 4 |
| 8 | 48.5001 | 0.75 | air |  |
| 9 | 187.8219 | 2.42 | 1.80518 / 25.43 | element 5 |
| 10 | -36.442 | 2 | air |  |
| 11 | -589.6173 | 1.94 | 1.58313 / 59.36 | element 6, asphere |
| 12 | 50.2001 | 4.7 | air |  |
| 13 | infinity | 3.61 | air | stop |
| 14 | -26.7986 | 2.87 | 1.6393 / 44.88 | element 7 |
| 15 | -14.1366 | 0.3 | air | asphere |
| 16 | 38.6798 | 3.63 | 1.61484 / 51.17 | element 8 |
| 17 | -39.7672 | 0.511 | air |  |
| 18 | -17.9337 | 1.5 | 1.7552 / 27.51 | element 9 |
| 19 | 80.2121 | 2.6991 | air |  |
| 20 | 129.1488 | 4.4 | 1.60311 / 60.7 | element 10 |
| 21 | -19.8416 | d21 | air |  |
| 22 | -28.8556 | 3.61 | 1.78472 / 25.68 | element 11 |
| 23 | -19.925 | 1.4222 | air |  |
| 24 | -20.7038 | 1.8 | 1.72916 / 54.68 | element 12 |
| 25 | 72.7471 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.3773E-05 | -2.2589E-07 | 9.5644E-09 | -1.8713E-10 |
| 15 | 0 | -8.3931E-08 | 8.1143E-08 | 7.1265E-10 | -4.544E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.4 | mm | 0.158 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 39.155), `f_2`
  (calculated 61.639). The spaces give the same difference in Embodiments 4 and 5.
- The text prints the last aspheric coefficient of surface 11 as +0.18713E-09. With a minus sign, as
  in Embodiment 4, real rays at the long end focus within 0.1 mm along the axis instead of 10 mm. So
  the minus sign was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
