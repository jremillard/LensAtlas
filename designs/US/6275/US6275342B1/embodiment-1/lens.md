# Scanner zoom lens with 2 diffractive faces, 52.3 to 88.6 mm

- lens: US6275342B1/embodiment-1
- source: US6275342B1
- example: Embodiment 1, table 1 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.3 to 88.6
- f_number: 5.8 to 5.09
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for copiers and scanners from the patent "Zoom lens system". It reads an
original 0.3 m away at three magnifications, -1/6.05, -1/4.28 and -1/3.03, while the original and
the sensor stay in place, 500 mm apart. 5 lenses are enough, because 2 faces carry a diffraction
grating of fine rings that corrects the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: at the paraxial image of the object; the patent does not print its distance. It is
  the last thickness.

| position | focal length | object distance | F-number | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 52.3 | 300.97 | 5.8 | 54.36 | 88.848 |
| 2 | 70.4 | 312.64 | 5.49 | 22.72 | 108.876 |
| 3 | 88.6 | 306.51 | 5.09 | 3.98 | 133.909 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.11 | 2.64 | 1.62 / 60.3 | element 1, asphere |
| 2 | 31.04 | 19.92 | air |  |
| 3 | 54.83 | 7 | 1.663 / 32.6 | diffractive, element 2, asphere |
| 4 | 91.72 | d4 | air | asphere |
| 5 | 22.97 | 4.91 | 1.5731 / 56.8 | element 3, asphere |
| 6 | -222.5 | 2.75 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 58.74 | 2.5 | 1.7539 / 28.7 | element 4 |
| 9 | 23.55 | 8.82 | air | asphere |
| 10 | -23.87 | 7 | 1.487 / 70.4 | element 5, asphere |
| 11 | -20.88 | d11 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.9077E-06 | -1.8524E-10 | -2.2784E-12 | 2.4519E-15 |
| 3 | 0 | -5.0278E-07 | 2.5326E-09 | 0 | 0 |
| 4 | 0 | -5.4379E-07 | 1.6E-09 | -2.485E-12 | 4.0637E-15 |
| 5 | 0 | -2.2442E-06 | -1.1951E-08 | -1.0172E-11 | -1.0053E-13 |
| 9 | 0 | 1.2028E-05 | 1.9792E-08 | 5.7968E-11 | -7.6131E-14 |
| 10 | 0 | -2.4448E-06 | 7.5555E-09 | -4.3521E-11 | 5.4974E-13 |
| 11 | 0 | 2.2152E-06 | 4.4505E-09 | 0 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 1.0258E-05 | -1.2763E-08 | -1.3002E-10 |
| 11 | -0.0001572 | 1.3906E-07 | -1.042E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.3 | mm | 0.209 | printed | table 1 in text.md |
| f_2 | focal length | position 2 | 70.4 | mm | 0.282 | printed | table 1 in text.md |
| f_3 | focal length | position 3 | 88.6 | mm | 0.354 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- Three powers of ten are damaged in the text ("0.24519 x 14", "0.40637 x 14", "-0.11951 x -7").
  They are read as 10^-14, 10^-14 and 10^-7, like the same terms in the other embodiments.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.03.
  The distance from the original to the image is then 499.8, 499.9 and 500.0 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
