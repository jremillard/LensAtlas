# Folded phone telephoto lens, 4 elements, 14 mm, f/2.8

- lens: US9316810B2/example-3
- source: US9316810B2
- example: Example 3, Tables 3A to 3E, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14 to None
- f_number: 2.8
- half_field_deg: 9.5
- wavelength_um: 0.5876
- reading: AI

## Description

A flat telephoto lens by Apple for phones. A glass prism behind the first two lenses turns the light
by 90 degrees, so that the long lens lies along the phone. It focuses down to 0.5 m by moving the
front pair of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.75 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.5 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D1 |
|---|---|---|---|
| 1 | infinity | 14 | 0.3687 |
| 2 | 500 | not given | 0.5841 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.338 | 1.2309 | 1.544 / 56.1 | element 1, asphere |
| 2 | -18.372 | 0.1001 | air | asphere |
| 3 | -7.831 | 0.3003 | 1.632 / 23.3 | element 2, asphere |
| 4 | -41.341 | D1 | air | asphere |
| 5 | infinity | 2.5 | 1.516 / 64.1 | prism |
| 6 | infinity | 2.5 | 1.516 / 64.1 | prism, fold mirror |
| 7 | infinity | 2.2538 | air |  |
| 8 | 24.767 | 0.3 | 1.544 / 56.1 | element 3, asphere |
| 9 | 4.726 | 2.3748 | air | asphere |
| 10 | 3.28 | 0.4299 | 1.632 / 23.3 | element 4, asphere |
| 11 | 3.249 | 0.6499 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter |
| 13 | infinity | 0.6913 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.14413857 | 2.25289E-03 | -4.35985E-04 | 1.58126E-04 | -2.19956E-05 | 1.26707E-06 | 0 |
| 2 | 0 | -1.44949E-04 | 8.53033E-04 | -2.98583E-05 | -4.00958E-05 | 6.97172E-06 | -3.43148E-07 |
| 3 | 0 | 1.69726E-02 | -1.80031E-03 | 7.69661E-05 | 2.47266E-07 | 0 | 0 |
| 4 | -7 | 1.84888E-02 | -2.91139E-03 | 3.3752E-04 | -2.07874E-05 | 6.34032E-07 | 0 |
| 8 | 0 | -1.90995E-02 | -3.44071E-04 | 1.04565E-04 | 0 | 0 | 0 |
| 9 | 0 | -1.63295E-02 | -4.10809E-05 | 1.16671E-04 | 0 | 0 | 0 |
| 10 | 0 | -9.69672E-03 | -5.27266E-05 | -5.46157E-06 | 0 | 0 | 0 |
| 11 | 0 | -1.3998E-02 | -1.30106E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 3, Tables 3A to 3E in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.6913 | mm | 0.03 | printed | last thickness of the table |
| im_2 | paraxial image distance from the last surface | position 2 | 0.6913 | mm | 0.04 | printed | last thickness of the table, near object |
| total_length | surface 1 to the image, along the light | position 1 | 14 | mm | 0.01 | printed | Table 3A in text.md: TTL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: the mirror at surface 6 stands straight across the light, and the signs of
  all radii, distances and aspheric terms behind it are turned round. In the patent the mirror is
  tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
