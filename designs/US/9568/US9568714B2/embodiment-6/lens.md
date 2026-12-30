# Small wide-angle projection lens f/2.8, embodiment 6

- lens: US9568714B2/embodiment-6
- source: US9568714B2
- example: Tables 11 and 12 in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.66
- f_number: 2.8
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: AI

## Description

Lens with a mirror behind the first element, two plastic lenses and one of glass. By Zhejiang Sunny
Optics Co., Ltd., from the patent "Projection lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 467 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.2163 | 0.4836 | 1.5351 / 55.78 | element 1, asphere |
| 2 | -3.8848 | 2.47 | air | asphere |
| 3 | infinity | 1.1751 | air | stop |
| 4 | 17.8461 | 0.6024 | 1.5351 / 55.78 | element 2, asphere |
| 5 | -2.6404 | 0.1 | air | asphere |
| 6 | 8.779 | 1.7821 | 1.6385 / 55.45 | element 3 |
| 7 | -5.3074 | 2.9945 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.0477 | 1.0848E-01 | -3.8339E-02 | 7.7327E-03 | 3.985E-05 | -4.619E-04 | 1.1639E-04 | -1.0413E-05 |
| 2 | -94.5295 | 2.9025E-01 | -2.0858E-01 | 2.6705E-01 | -1.621E-01 | -3.2768E-03 | 4.9433E-02 | -1.4619E-02 |
| 4 | -371.1687 | -7.6979E-04 | 4.3541E-03 | -2.3774E-03 | 1.4695E-03 | -1.7607E-03 | 9.0937E-04 | -2.2329E-04 |
| 5 | -1.8237 | -7.3643E-03 | 8.5003E-04 | 2.5492E-03 | -1.5015E-03 | 1.0432E-03 | -7.988E-04 | 1.7294E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 1.66 | mm | 0.075 | printed | Tables 11 and 12 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 2.9945 | mm | 0.11 | printed | Tables 11 and 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths of the lens and of its three elements are printed for a longer wavelength than
  the indices (d line). With the indices lowered by 1.5 % of n - 1 (near infrared) all four agree
  with the print, and the image falls near the printed place; with the indices at the d line the
  focal length is 2 to 4 % shorter.
- The mirror at 45 degrees behind the first lens is left out here and the path unfolded: 1.9 mm to
  the mirror and 0.57 mm behind it make 2.47 mm.
- The half field follows from the printed ratio ImgH/D = 0.53: half the diagonal of the screen
  divided by its distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
