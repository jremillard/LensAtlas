# Wafer-level camera lens, 6 layers

- lens: US8279535B2/embodiment-1
- source: US8279535B2
- example: First embodiment, tables I-1 and I-2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by OmniVision from the patent "Image capture lens modules and image capture
systems". It is made of two glass plates with resin lenses on both sides, produced as whole wafers.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.827401599 | 0.28 | 1.515 / 56 | element 1, asphere |
| 2 | infinity | 0.5 | 1.516 / 62.6 | element 2 |
| 3 | infinity | 0.025 | 1.596 / 29.5 | element 3, asphere |
| 4 | 2.60157704 | 0.327522488 | air |  |
| 5 | -2.371180719 | 0.189580412 | 1.596 / 29.5 | element 4, asphere |
| 6 | infinity | 0.9 | 1.516 / 62.6 | element 5 |
| 7 | infinity | 0.38502141 | 1.596 / 29.5 | element 6, asphere |
| 8 | 25.44127032 | 0.2 | air |  |
| 9 | infinity | 0.5 | 1.52 / 60 | cover glass |
| 10 | infinity | 0.049 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.76727 | 1.7087E-01 | 1.3369E-01 | 1.82595E-01 | 4.6112E-01 | 0 | 0 |
| 3 | 22.07637 | -2.275E-02 | 2.3292E-01 | -1.01363E+00 | 1.840486E+00 | 0 | 0 |
| 5 | 0 | -5.5893E-01 | 1.22802E+00 | -1.4227E+01 | 4.490806E+01 | -5.03873E+01 | -8.50274E+01 |
| 7 | 7.00271 | -7.828E-02 | 8.154E-02 | -1.3674E-01 | 9.356E-02 | -3.135E-02 | 4.11E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.049 | mm | 0.02 | printed | table I-1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length. The table gives 2.988 mm.
- The Abbe number of the second resin is printed as 295, without its decimal point. It is 29.5.
- In the aspheric table the column K holds the radius again. The next columns are read as K, A4, A6
  and so on to A14. With that reading the lens is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
