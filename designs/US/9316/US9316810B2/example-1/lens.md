# Folded phone telephoto lens, 4 elements, 10 mm, f/2.8

- lens: US9316810B2/example-1
- source: US9316810B2
- example: Example 1, Tables 1A to 1D, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: AI

## Description

A flat telephoto lens by Apple for phones. A mirror behind the first two lenses turns the light by
90 degrees, so that the long lens lies along the phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.489 | 1.1892 | 1.544 / 56.1 | element 1, asphere |
| 2 | -33.023 | 0.1023 | air | asphere |
| 3 | infinity | 0.1286 | air | stop |
| 4 | 6.517 | 0.4155 | 1.632 / 23.3 | element 2, asphere |
| 5 | 2.275 | 2.1916 | air | asphere |
| 6 | infinity | 2.1916 | air | fold mirror |
| 7 | 28.082 | 0.5675 | 1.544 / 56.1 | element 3, asphere |
| 8 | 2.339 | 0.1236 | air | asphere |
| 9 | 6.571 | 0.7883 | 1.632 / 23.3 | element 4, asphere |
| 10 | -11.711 | 0.2073 | air | asphere |
| 11 | infinity | 0.3 | 1.516 / 64.1 | filter |
| 12 | infinity | 0.5852 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.47210442 | -1.1998E-03 | -4.55996E-03 | 2.22996E-03 | -7.51167E-04 | 7.45241E-05 | 0 |
| 2 | 0 | 8.85341E-03 | -3.00683E-03 | 2.03529E-04 | 3.78264E-04 | -1.52828E-04 | 2.93711E-05 |
| 4 | -2.47026832 | -6.02965E-03 | 3.72173E-03 | -5.0652E-03 | 2.81896E-03 | -4.62047E-04 | 0 |
| 5 | -5.00998338 | 4.66655E-02 | -1.23712E-02 | 1.13551E-02 | -8.65658E-03 | 5.07613E-03 | -1.05505E-03 |
| 7 | 0 | -7.58585E-02 | 8.42664E-03 | 2.48418E-03 | -6.75744E-04 | -1.02719E-04 | 3.89598E-05 |
| 8 | 0 | -8.62773E-02 | 1.20125E-02 | -3.12257E-04 | -4.6073E-04 | 6.26149E-05 | 0 |
| 9 | 0 | -9.93244E-03 | 3.33689E-03 | -1.53672E-04 | -1.37639E-04 | 0 | 0 |
| 10 | 0 | -2.25546E-02 | 1.19528E-02 | -1.78162E-03 | -2.54279E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | lens table of Example 1, Tables 1A to 1D in text.md |
| im | paraxial image distance from the last surface |  | 0.5852 | mm | 0.06 | printed | last thickness of the table |
| total_length | surface 1 to the image, along the light |  | 8.8 | mm | 0.01 | printed | Table 1A in text.md: TTL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: the mirror at surface 6 stands straight across the light, and the signs of
  all radii, distances and aspheric terms behind it are turned round. In the patent the mirror is
  tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
