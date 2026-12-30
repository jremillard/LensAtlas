# Small wide-angle projection lens f/2.8, embodiment 1

- lens: US9568714B2/embodiment-1
- source: US9568714B2
- example: Tables 1 and 2 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.56
- f_number: 2.8
- half_field_deg: 30.1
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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.2163 | 0.4717 | 1.5351 / 55.78 | element 1, asphere |
| 2 | -3.8848 | 0.5552 | air | asphere |
| 3 | infinity | 2.55 | 1.5168 / 64.2 | element 2 |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 1.4357 | air | stop |
| 6 | 17.8461 | 1.1684 | 1.5351 / 55.78 | element 3, asphere |
| 7 | -2.6404 | 0.0921 | air | asphere |
| 8 | 8.779 | 1.8211 | 1.6385 / 55.45 | element 4 |
| 9 | -5.3074 | 2.9059 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.6544 | 1.1192E-01 | -3.8564E-02 | 7.6475E-03 | 4.5286E-05 | -4.5501E-04 | 1.1758E-04 | -1.0982E-05 |
| 2 | -150.6171 | 3.0015E-01 | -2.1827E-01 | 2.6531E-01 | -1.6131E-01 | -3.027E-03 | 4.9111E-02 | -1.5123E-02 |
| 6 | -60.3983 | 4.4291E-03 | 6.3563E-03 | -2.7209E-03 | 1.1149E-03 | -1.7835E-03 | 1.0267E-03 | -1.1724E-04 |
| 7 | -2.6443 | -4.4377E-03 | 1.8424E-04 | 2.821E-03 | -1.2475E-03 | 1.1221E-03 | -7.888E-04 | 1.8278E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.56 | mm | 0.07 | printed | Tables 1 and 2 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 2.9059 | mm | 0.11 | printed | Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the lens and of its three elements are printed for a longer wavelength than
  the indices (d line). With the indices lowered by 1.5 % of n - 1 (near infrared) all four agree
  with the print, and the image falls near the printed place; with the indices at the d line the
  focal length is 2 to 4 % shorter.
- The table gives the reflecting prism unfolded, as a plane plate.
- The half field follows from the printed ratio ImgH/D = 0.58: half the diagonal of the screen
  divided by its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
