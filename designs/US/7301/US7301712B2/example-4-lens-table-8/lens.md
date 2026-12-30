# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-4-lens-table-8
- source: US7301712B2
- example: Example 4 (lens table 8), in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: not given
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same", for small cameras in phones. The stop stands in front, all
three lenses are plastic. The focal length is 3.3 mm, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -4.6301 | 1.4219 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7717 | 0.1 | air | asphere |
| 4 | 14.7558 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.8247 | 0.5796 | air | asphere |
| 6 | -70.4957 | 1.2848 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -1.7517 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.10 |  |
| 9 | infinity | 0.855 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -25.5256 | -1.5903E-01 | 2.8109E-01 | -9.4603E-01 | 9.6575E-01 |
| 3 | -3.1402 | -1.2192E-01 | 5.8307E-03 | 1.2448E-02 | -7.192E-03 |
| 4 | 0 | -1.6052E-02 | -2.7695E-02 | 2.4775E-02 | -3.9737E-03 |
| 5 | -5.289 | -6.1415E-03 | 1.9045E-02 | -1.8452E-02 | 4.8187E-03 |
| 6 | 0 | -6.2427E-02 | 7.8799E-02 | -2.5631E-02 | 6.4222E-05 |
| 7 | -1.5765 | -1.3739E-02 | -8.3395E-03 | 1.141E-02 | -2.7793E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0132 | printed | lens table of Example 4 (lens table 8) in text.md |
| bf | image distance | behind the cover glass | 0.855 | mm | 0.00342 | printed | last thickness of the lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Image height in the patent: 2.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
