# Small wide-angle projection lens f/2.8, embodiment 2

- lens: US9568714B2/embodiment-2
- source: US9568714B2
- example: Tables 3 and 4 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.26
- f_number: 2.8
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: AI

## Description

Lens with a reflecting prism behind the first element, two plastic lenses and one of glass. By
Zhejiang Sunny Optics Co., Ltd., from the patent "Projection lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 467 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.601 | 0.4265 | 1.5351 / 55.78 | element 1, asphere |
| 2 | 101.0876 | 0.6491 | air | asphere |
| 3 | infinity | 2.6348 | 1.5168 / 64.2 | element 2 |
| 4 | infinity | 0.1391 | air |  |
| 5 | infinity | 1.2536 | air | stop |
| 6 | 9.384 | 1.2821 | 1.5351 / 55.78 | element 3, asphere |
| 7 | -2.3465 | 0.4794 | air | asphere |
| 8 | 20.1827 | 1.3155 | 1.6385 / 55.45 | element 4 |
| 9 | -3.5629 | 2.511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.1953 | 1.1315E-01 | -3.8444E-02 | 7.6267E-03 | 3.5348E-05 | -4.6155E-04 | 1.1602E-04 | -1.0199E-05 |
| 2 | 100.0002 | 3.2052E-01 | -2.1275E-01 | 2.6765E-01 | -1.6027E-01 | -2.7766E-03 | 4.9352E-02 | -1.5239E-02 |
| 6 | -62.7585 | 3.3334E-03 | 5.5444E-03 | -1.1355E-03 | 2.2652E-03 | -1.516E-03 | 6.8382E-04 | -6.1948E-04 |
| 7 | -2.9212 | -6.3743E-03 | 7.713E-05 | 3.0859E-03 | -8.795E-04 | 1.4701E-03 | -8.002E-04 | 8.3962E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.26 | mm | 0.057 | printed | Tables 3 and 4 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 2.511 | mm | 0.11 | printed | Tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the lens and of its three elements are printed for a longer wavelength than
  the indices (d line). With the indices lowered by 1.5 % of n - 1 (near infrared) all four agree
  with the print, and the image falls near the printed place; with the indices at the d line the
  focal length is 2 to 4 % shorter.
- The table gives the reflecting prism unfolded, as a plane plate.
- The half field follows from the printed ratio ImgH/D = 0.45: half the diagonal of the screen
  divided by its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
