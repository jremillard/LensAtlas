# Telephoto lens with a diffractive surface, 585 mm, f/4.12

- lens: US8526124B2/embodiment-3
- source: US8526124B2
- example: Numerical Embodiment 3, in text.md
- type: camera lens, telephoto
- elements: 14
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 585
- f_number: 4.12
- half_field_deg: 2.118
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Canon. A diffractive surface between two elements takes away part of the color
error, so the lens can be short and light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.118 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 172.485 | 16.75 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 1396.706 | 70.88 | air |  |
| 3 | 140.134 | 6 | 1.73800 / 32.3 | element 2, asphere |
| 4 | 88.484 | 22.66 | 1.43875 / 94.9 | diffractive, element 3 |
| 5 | -1586.378 | 59.03 | air |  |
| 6 | 294.962 | 5.97 | 1.80809 / 22.8 | element 4 |
| 7 | -239.829 | 4 | 1.85026 / 32.3 | element 5 |
| 8 | 120.235 | 68.3 | air |  |
| 9 | infinity | 7 | air | stop |
| 10 | 328.303 | 1.9 | 1.80610 / 33.3 | element 6 |
| 11 | 72.846 | 4.52 | 1.48749 / 70.2 | element 7 |
| 12 | -181.741 | 5 | air |  |
| 13 | 112.813 | 5.16 | 1.84666 / 23.9 | element 8 |
| 14 | -210.445 | 2.2 | 1.72916 / 54.7 | element 9 |
| 15 | 52.416 | 3.71 | air |  |
| 16 | -235.285 | 1.81 | 1.77250 / 49.6 | element 10 |
| 17 | 92.861 | 9.32 | air |  |
| 18 | 74.058 | 11.62 | 1.62588 / 35.7 | element 11 |
| 19 | -30.69 | 1.8 | 1.59282 / 68.6 | element 12 |
| 20 | -819.955 | 0.15 | air |  |
| 21 | 86.889 | 7.02 | 1.65412 / 39.7 | element 13 |
| 22 | -46.837 | 2.5 | 1.80809 / 22.8 | element 14 |
| 23 | 270.732 | 15 | air |  |
| 24 | infinity | 2 | 1.51633 / 64.1 | filter |
| 25 | infinity | 84.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.150652 | -6.88242E-09 | -5.06956E-13 | 9.93314E-18 | -1.5975E-21 |
| 3 | -0.0907249 | -3.77743E-09 | 1.11841E-12 | -1.42203E-16 | 2.80072E-20 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 | C16 | C18 | C20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -1.71811E-05 | -6.42248E-10 | 2.36386E-13 | -1.23325E-16 | 1.80914E-20 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 585 | mm | 2.34 | printed | lens table of Numerical Embodiment 3 |
| bf | paraxial image distance from the last surface |  | 84.01 | mm | 0.336 | printed | Numerical Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is calculated from the printed image height of 21.64 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
