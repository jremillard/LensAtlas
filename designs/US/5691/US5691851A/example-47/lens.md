# Zoom lens, 13 elements, 29 to 100.99 mm, f/2.91 to 8.2

- lens: US5691851A/example-47
- source: US5691851A
- example: Example 47 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 100.99
- f_number: 2.91 to 8.2
- half_field_deg: 36.75 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 29 to 100.99 mm at f/2.91 to 8.2, with a half field of 36.75 to 12.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 2.91 | 36.75 | 8.75 | 1.8 | 5.02 | 9.77 | 8.249173 |
| 2 | 52.54 | not given | not given | 6.46 | 4.09 | 2.73 | 4.27 | 27.7636 |
| 3 | 100.99 | 8.2 | 12.1 | 3.73 | 6.83 | 0 | 0.99 | 63.68436 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -68.08 | 1.3 | 1.77249 / 49.6 | element 1 |
| 2 | 21.38 | 1.52 | air |  |
| 3 | 27.45 | 2.5 | 1.80518 / 25.4 | element 2 |
| 4 | 72.6 | d4 | air |  |
| 5 | 43.77 | 1 | 1.80518 / 25.4 | element 3 |
| 6 | 18.88 | 3.1 | 1.48749 / 70.2 | element 4 |
| 7 | -100.47 | 0.2 | air |  |
| 8 | 21.37 | 3 | 1.58312 / 59.4 | element 5 |
| 9 | -62.73 | d9 | air |  |
| 10 | -25.6 | 1 | 1.71999 / 50.3 | element 6 |
| 11 | 38.33 | 2.5 | 1.68893 / 31.1 | element 7 |
| 12 | -56.02 | d12 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | 405.22 | 1.8 | 1.80518 / 25.4 | element 8 |
| 15 | -49.94 | 0.12 | air | asphere |
| 16 | 130.24 | 1.1 | 1.84665 / 23.8 | element 9 |
| 17 | 22.52 | 3.9 | 1.48749 / 70.2 | element 10 |
| 18 | -19.77 | d18 | air |  |
| 19 | -77.79 | 2.2 | 1.84665 / 23.8 | element 11 |
| 20 | -31.11 | 1.22 | air |  |
| 21 | -50.83 | 1.5 | 1.77249 / 49.6 | element 12 |
| 22 | 155.32 | 4 | air |  |
| 23 | -18.6 | 1.5 | 1.77249 / 49.6 | element 13 |
| 24 | 146.9 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -28.33 | -1.93E-06 | 1.313E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 47 in text.md |
| f_2 | focal length | position 2 | 52.54 | mm | 0.21 | printed | Example 47 in text.md |
| f_3 | focal length | position 3 | 100.99 | mm | 0.404 | printed | Example 47 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 15 is printed as -2.833E-01. With 10^+1, as printed for this surface
  in examples 44 and 51, the light meets sixteen times better; the same holds for examples 48 and
  49.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.022 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
