# Folded phone telephoto lens, 4 elements, 14 mm, f/2.8

- lens: US9316810B2/example-2
- source: US9316810B2
- example: Example 2, Tables 2A to 2E, in text.md
- type: miniature camera lens
- elements: 4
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

A flat telephoto lens by Apple for phones. A mirror behind the first two lenses turns the light by
90 degrees, so that the long lens lies along the phone. It focuses down to 0.5 m by moving the front
pair of lenses.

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
| 1 | infinity | 14 | 0.4594 |
| 2 | 500 | not given | 0.7756 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.482 | 1.2406 | 1.544 / 56.1 | element 1, asphere |
| 2 | -30.806 | 0.1 | air | asphere |
| 3 | -9.962 | 0.3 | 1.632 / 23.3 | element 2, asphere |
| 4 | 387.112 | D1 | air | asphere |
| 5 | infinity | 2.5 | air |  |
| 6 | infinity | 2.5 | air | fold mirror |
| 7 | infinity | 1.2921 | air |  |
| 8 | 4.391 | 0.46 | 1.544 / 56.1 | element 3, asphere |
| 9 | 2.87 | 1.8939 | air | asphere |
| 10 | 4.509 | 1.0328 | 1.632 / 23.3 | element 4, asphere |
| 11 | 4.336 | 0.6616 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter |
| 13 | infinity | 0.8596 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.20747815 | 2.18925E-03 | -4.15897E-04 | 1.57623E-04 | -2.2593E-05 | 1.25335E-06 | 0 |
| 2 | 0 | -7.43087E-05 | 8.40447E-04 | -3.24246E-05 | -4.0705E-05 | 7.10947E-06 | -3.45484E-07 |
| 3 | 0 | 1.69399E-02 | -1.79418E-03 | 7.82291E-05 | 5.06342E-07 | 0 | 0 |
| 4 | 0 | 1.88597E-02 | -2.9069E-03 | 3.47662E-04 | -1.97174E-05 | 3.39851E-07 | 0 |
| 8 | 0 | -1.01087E-02 | -1.11881E-03 | 7.70792E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.39314E-02 | -1.23303E-03 | 3.71598E-05 | 0 | 0 | 0 |
| 10 | 0 | -1.27671E-02 | 1.14186E-04 | -3.59233E-05 | 0 | 0 | 0 |
| 11 | 0 | -1.85383E-02 | 1.75209E-04 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 2, Tables 2A to 2E in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.8596 | mm | 0.03 | printed | last thickness of the table |
| im_2 | paraxial image distance from the last surface | position 2 | 0.8596 | mm | 0.04 | printed | last thickness of the table, near object |
| total_length | surface 1 to the image, along the light | position 1 | 13.6 | mm | 0.01 | printed | Table 2A in text.md: TTL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: the mirror at surface 6 stands straight across the light, and the signs of
  all radii, distances and aspheric terms behind it are turned round. In the patent the mirror is
  tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
