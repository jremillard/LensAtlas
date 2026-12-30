# Camera module lens, 3 elements, 4 mm, f/2.8

- lens: US6466377B1/example-3
- source: US6466377B1
- example: Example 3 in text.md
- type: camera module lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.8
- half_field_deg: 30.05
- wavelength_um: 0.5876
- reading: AI

## Description

A camera module lens by Enplas Corporation from the patent "Image pickup lens system". It has 3
elements and 6 aspheric surfaces. The focal length is 4 mm at f/2.8, with a half field of 30.05
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.12 | air | stop |
| 2 | -3.211 | 1.4696 | 1.49 / 57.8 | element 1, asphere |
| 3 | -0.988 | 0.2415 | air | asphere |
| 4 | 16.263 | 0.966 | 1.58 / 30 | element 2, asphere |
| 5 | 0.993 | 0.5 | air | asphere |
| 6 | 3.781 | 1.46 | 1.49 / 57.8 | element 3, asphere |
| 7 | -2.282 | 0 | air | asphere |
| 8 | infinity | 1.95 | 1.52 | cover glass |
| 9 | infinity | 1.3624 | air | cover glass, to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 5.929735 | -2.859071E-02 | 1.046176E-02 | -9.219272E-02 | 6.782276E-02 |
| 3 | -2.36003 | -4.43152E-02 | -2.603456E-02 | 1.730786E-02 | -6.694795E-03 |
| 4 | -15.38654 | -1.413687E-02 | -8.950297E-03 | 4.501324E-03 | -4.155513E-04 |
| 5 | -3.993883 | -1.153873E-02 | 8.889962E-03 | -5.586444E-03 | 9.309323E-04 |
| 6 | 0 | -4.418279E-02 | 3.261525E-02 | -9.287161E-03 | 9.445557E-04 |
| 7 | -0.5831106 | 9.874002E-03 | -7.137743E-03 | 5.355318E-03 | -6.681037E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.068 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.3624 | mm | 0.12 | printed | Example 3 in text.md |
| f_element1 | focal length of element 1 | surfaces 2 and 3 | 2.37 | mm | 0.038 | printed | Example 3 in text.md |
| f_element2 | focal length of element 2 | surfaces 4 and 5 | -1.85 | mm | 0.03 | printed | Example 3 in text.md |
| f_element3 | focal length of element 3 | surfaces 6 and 7 | 3.13 | mm | 0.05 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes are printed with two decimals only, so calculated focal lengths differ from the
  printed ones by up to 1.6 %. The expected values have wide tolerances for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
