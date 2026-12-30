# Small wide-angle projection lens f/2.8, embodiment 5

- lens: US9568714B2/embodiment-5
- source: US9568714B2
- example: Tables 9 and 10 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.05
- f_number: 2.8
- half_field_deg: 22.8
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
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.4646 | 0.514 | 1.5351 / 55.78 | element 1, asphere |
| 2 | 11.1734 | 0.6292 | air | asphere |
| 3 | infinity | 1.9948 | 1.5168 / 64.2 | element 2 |
| 4 | infinity | 0.0752 | air |  |
| 5 | infinity | 1.2635 | air | stop |
| 6 | 4.3484 | 1.4499 | 1.5351 / 55.78 | element 3, asphere |
| 7 | -2.128 | 0.0921 | air | asphere |
| 8 | -240.4137 | 0.5721 | 1.6385 / 55.45 | element 4 |
| 9 | -3.4338 | 2.493 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.0527 | 1.1219E-01 | -3.853E-02 | 7.6289E-03 | 5.1083E-05 | -4.7277E-04 | 1.1072E-04 | -7.5456E-06 |
| 2 | -14.7194 | 3.5996E-01 | -2.0618E-01 | 2.6867E-01 | -1.5763E-01 | -1.4009E-03 | 5.6362E-02 | -1.8603E-02 |
| 6 | -39.3139 | 5.8884E-03 | 7.4942E-03 | -1.1417E-04 | 2.2185E-03 | -1.626E-03 | 8.9247E-04 | -1.5336E-04 |
| 7 | -2.6316 | -8.97E-03 | -6.0808E-04 | 2.8704E-03 | -7.5844E-04 | 1.635E-03 | -6.8646E-04 | 1.2246E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.05 | mm | 0.047 | printed | Tables 9 and 10 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 2.493 | mm | 0.11 | printed | Tables 9 and 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the lens and of its three elements are printed for a longer wavelength than
  the indices (d line). With the indices lowered by 1.5 % of n - 1 (near infrared) all four agree
  with the print, and the image falls near the printed place; with the indices at the d line the
  focal length is 2 to 4 % shorter.
- The table gives the reflecting prism unfolded, as a plane plate.
- The half field follows from the printed ratio ImgH/D = 0.42: half the diagonal of the screen
  divided by its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
