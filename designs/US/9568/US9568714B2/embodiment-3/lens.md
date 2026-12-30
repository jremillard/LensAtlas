# Small wide-angle projection lens f/2.8, embodiment 3

- lens: US9568714B2/embodiment-3
- source: US9568714B2
- example: Tables 5 and 6 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.66
- f_number: 2.8
- half_field_deg: 32.2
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
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.2123 | 0.4774 | 1.5351 / 55.78 | element 1, asphere |
| 2 | -3.6559 | 0.51 | air | asphere |
| 3 | infinity | 2.5524 | 1.5168 / 64.2 | element 2 |
| 4 | infinity | 0.0513 | air |  |
| 5 | infinity | 1.4025 | air | stop |
| 6 | -399.9996 | 1.0971 | 1.5351 / 55.78 | element 3, asphere |
| 7 | -2.5291 | 0.1267 | air | asphere |
| 8 | 15.0123 | 2.0931 | 1.6385 / 55.45 | element 4 |
| 9 | -4.0415 | 3.1857 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.0087 | 1.1185E-01 | -3.8569E-02 | 7.6467E-03 | 4.2051E-05 | -4.5795E-04 | 1.1673E-04 | -1.0594E-05 |
| 2 | -139.7 | 2.9979E-01 | -2.1847E-01 | 2.6502E-01 | -1.6168E-01 | -3.3097E-03 | 4.8987E-02 | -1.5045E-02 |
| 6 | 499.8527 | 3.1837E-03 | 5.699E-03 | -3.0622E-03 | 9.2828E-04 | -1.8127E-03 | 1.0557E-03 | -1.1471E-04 |
| 7 | -2.7015 | -4.5767E-03 | -2.8222E-04 | 2.5765E-03 | -1.2275E-03 | 1.1901E-03 | -7.7192E-04 | 1.616E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.66 | mm | 0.075 | printed | Tables 5 and 6 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 3.1857 | mm | 0.11 | printed | Tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the lens and of its three elements are printed for a longer wavelength than
  the indices (d line). With the indices lowered by 1.5 % of n - 1 (near infrared) all four agree
  with the print, and the image falls near the printed place; with the indices at the d line the
  focal length is 2 to 4 % shorter.
- The table gives the reflecting prism unfolded, as a plane plate.
- The half field follows from the printed ratio ImgH/D = 0.63: half the diagonal of the screen
  divided by its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
