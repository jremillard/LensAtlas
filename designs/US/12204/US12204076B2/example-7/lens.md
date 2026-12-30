# Miniature camera lens, 5 elements, 14 mm, f/2.8

- lens: US12204076B2/example-7
- source: US12204076B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14
- f_number: 2.8
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on folded telephoto lenses for telephones. It
has 5 elements and 8 aspheric surfaces. The focal length is 14 mm at f/2.8, with a half field of 13
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image: surface 15, plane.

| position | focal length | object distance | F-number | half field (deg) | d14 |
|---|---|---|---|---|---|
| 1 | 14 | infinity | 2.8 | 13 | -0.9929 |
| 2 | not given | 1000 | not given | not given | -1.1865 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 3.499 | 1.4878 | 1.544 / 56.1 | element 1 |
| 2 | even asphere | -107.676 | 0.1781 | air |  |
| 3 | sphere | infinity | 0 | air |  |
| 4 | even asphere | 10.358 | 0.4773 | 1.632 / 23.3 | element 2 |
| 5 | even asphere | 3.977 | 0.7568 | air |  |
| 6 | sphere | infinity | 2.4 | 1.516 / 64.1 | prism |
| 7 | sphere | infinity | -2.4 | mirror | element 3 |
| 8 | sphere | infinity | -1.6868 | air |  |
| 9 | even asphere | 9.441 | -0.4773 | 1.544 / 56.1 | element 4 |
| 10 | even asphere | -12.5 | -0.4665 | air |  |
| 11 | even asphere | -16.258 | -1.1784 | 1.632 / 23.3 | element 5 |
| 12 | even asphere | -279.92 | -0.9981 | air |  |
| 13 | sphere | infinity | -0.3 | 1.516 / 64.1 | filter |
| 14 | sphere | infinity | d14 | air | to the image |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.19539E-05 | 0 | 0 | 0 |
| 2 | 0 | 1.95937E-03 | -7.07338E-05 | 0 | 0 |
| 4 | 0 | 9.1345E-04 | 2.40771E-04 | -2.37733E-05 | 0 |
| 5 | 0 | 2.39937E-03 | 9.75313E-04 | -1.00714E-04 | 3.1644E-05 |
| 9 | 0 | 1.26288E-02 | 6.63474E-05 | -7.62897E-05 | 0 |
| 10 | 0 | 8.98375E-03 | 6.8297E-04 | -8.21604E-05 | 0 |
| 11 | 0 | 3.1141E-03 | 7.80267E-04 | 0 | 0 |
| 12 | 0 | 5.27002E-03 | 3.43482E-05 | 1.19644E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A mirror turns the light by 90 degrees. The rows are written along the axis; distances after the
  mirror are negative, as in the patent.
- The coefficients are printed with the curvature 1/R, which agrees with the radius.
- Position 2 is the setting for a near object. Its focal length is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
