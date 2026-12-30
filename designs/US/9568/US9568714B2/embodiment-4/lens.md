# Small wide-angle projection lens f/2.8, embodiment 4

- lens: US9568714B2/embodiment-4
- source: US9568714B2
- example: Tables 7 and 8 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.27
- f_number: 2.8
- half_field_deg: 24.7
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
- Half field: 24.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.1657 | 0.4679 | 1.5351 / 55.78 | element 1, asphere |
| 2 | -4.2718 | 0.6078 | air | asphere |
| 3 | infinity | 2.567 | 1.5168 / 64.2 | element 2 |
| 4 | infinity | 0.2031 | air |  |
| 5 | infinity | 1.32 | air | stop |
| 6 | 7.211 | 1.6244 | 1.5351 / 55.78 | element 3, asphere |
| 7 | -2.4405 | 0.05 | air | asphere |
| 8 | -64.3842 | 0.9 | 1.6385 / 55.45 | element 4 |
| 9 | -3.4327 | 2.9022 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.9657 | 1.0906E-01 | -3.8592E-02 | 7.7024E-03 | 4.1868E-05 | -4.6155E-04 | 1.1588E-04 | -1.0222E-05 |
| 2 | -197.4554 | 3.0748E-01 | -2.1935E-01 | 2.651E-01 | -1.616E-01 | -3.3563E-03 | 4.8965E-02 | -1.49E-02 |
| 6 | -113.1454 | 1.4424E-03 | 2.6764E-03 | -4.3362E-03 | 4.5128E-04 | -1.9827E-03 | 1.1772E-03 | 3.0526E-04 |
| 7 | -2.2567 | -7.0733E-03 | -9.4089E-04 | 2.484E-03 | -1.3392E-03 | 1.1284E-03 | -7.7586E-04 | 1.7837E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.27 | mm | 0.057 | printed | Tables 7 and 8 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 2.9022 | mm | 0.11 | printed | Tables 7 and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the lens and of its three elements are printed for a longer wavelength than
  the indices (d line). With the indices lowered by 1.5 % of n - 1 (near infrared) all four agree
  with the print, and the image falls near the printed place; with the indices at the d line the
  focal length is 2 to 4 % shorter.
- The table gives the reflecting prism unfolded, as a plane plate.
- The half field follows from the printed ratio ImgH/D = 0.46: half the diagonal of the screen
  divided by its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
