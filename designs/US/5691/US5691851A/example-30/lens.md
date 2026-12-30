# Zoom lens, 11 elements, 28.8 to 101.83 mm, f/4.3 to 9

- lens: US5691851A/example-30
- source: US5691851A
- example: Example 30 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.83
- f_number: 4.3 to 9
- half_field_deg: 36.9 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 28.8 to 101.83 mm at f/4.3 to 9, with a half field of 36.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.3 | 36.9 | 1.62 | 11.85 | 2.46 | 7.98 | 8.716298 |
| 2 | 54.15 | not given | not given | 2.35 | 7.3 | 5.63 | 3.33 | 27.03516 |
| 3 | 101.83 | 9 | 12 | 1.62 | 0.74 | 10.26 | 0.66 | 54.16115 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -581.199 | 2.5 | 1.620041 / 36.3 | element 1 |
| 2 | -66.069 | d2 | air |  |
| 3 | -35.436 | 1.2 | 1.772499 / 49.6 | element 2 |
| 4 | 34.543 | 0.73 | air |  |
| 5 | 37.396 | 2.5 | 1.84666 / 23.8 | element 3 |
| 6 | 305.468 | d6 | air |  |
| 7 | 18.621 | 1 | 1.84666 / 23.8 | element 4 |
| 8 | 12.655 | 3.7 | 1.48749 / 70.2 | element 5 |
| 9 | -30.834 | 0.8 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -24.37 | 1 | 1.805181 / 25.4 | element 6, asphere |
| 12 | -47.651 | 0.3 | air |  |
| 13 | -27.132 | 6.11 | 1.568832 / 56.3 | element 7 |
| 14 | -11.667 | 0.3 | air |  |
| 15 | -20.135 | 2.4 | 1.583126 / 59.4 | element 8, asphere |
| 16 | -14.01 | d16 | air |  |
| 17 | -33.117 | 2.8 | 1.761821 / 26.5 | element 9 |
| 18 | -18.472 | 0.44 | air |  |
| 19 | -34.054 | 1.3 | 1.804 / 46.6 | element 10 |
| 20 | -290.703 | 4.61 | air |  |
| 21 | -14.115 | 1.5 | 1.712995 / 53.8 | element 11 |
| 22 | 217.933 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 4.3216 | -1.27119E-04 | -1.16606E-06 | -1.11319E-08 |
| 15 | 1.27796 | 1.28096E-05 | 3.36944E-07 | 2.31897E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 30 in text.md |
| f_2 | focal length | position 2 | 54.15 | mm | 0.217 | printed | Example 30 in text.md |
| f_3 | focal length | position 3 | 101.83 | mm | 0.407 | printed | Example 30 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms are printed for R10 and R14, as in examples 29 and 31, but here row 10 is the
  stop: they belong to surfaces 11 and 15. The light meets a hundred times better so.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0031 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
