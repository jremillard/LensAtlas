# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-2-lens-table-2
- source: US7301712B2
- example: Example 2 (lens table 2), in text.md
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
imaging system incorporating the same", for small cameras in phones. The stop stands in front, its
first two lenses are glass and the third is plastic. The focal length is 3.3 mm, with a half field
of 36 degrees.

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
| 2 | -163.0826 | 1.2486 | 1.71700 / 47.90 | element 1, asphere |
| 3 | -0.8468 | 0.1 | air | asphere |
| 4 | -7.1595 | 0.6 | 1.84666 / 23.80 | element 2, asphere |
| 5 | 1.0846 | 0.4862 | air | asphere |
| 6 | 2.8595 | 0.9365 | 1.52542 / 55.78 | element 3, asphere |
| 7 | 21.6886 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.51633 / 64.10 |  |
| 9 | infinity | 0.4488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 17.3876 | -1.6527E-01 | 1.6223E-01 | -7.9356E-01 | 4.3502E-01 |
| 3 | -3.7934 | -1.5515E-01 | -1.2895E-03 | 5.4504E-03 | -1.9223E-02 |
| 4 | 0 | 6.7955E-02 | -5.9704E-02 | 3.8965E-02 | -3.5723E-03 |
| 5 | -8.5753 | 2.175E-02 | 4.8974E-02 | -4.1661E-02 | 1.8845E-02 |
| 6 | 0 | -2.0748E-01 | 1.085E-01 | -4.7593E-02 | 5.6268E-03 |
| 7 | -23.8701 | -4.0887E-02 | -7.4333E-03 | 7.2471E-03 | -2.3127E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.0132 | printed | lens table of Example 2 (lens table 2) in text.md |
| bf | image distance | behind the cover glass | 0.4488 | mm | 0.0018 | printed | last thickness of the lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Image height in the patent: 2.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
