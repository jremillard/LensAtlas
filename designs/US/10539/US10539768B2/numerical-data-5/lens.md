# Zoom lens with 1.6x rear converter, 18 elements, 29.31 to 85.61 mm, f/5.61 to 9.3

- lens: US10539768B2/numerical-data-5
- source: US10539768B2
- example: Numerical Value Data 5, tables 5 and 7 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.31 to 85.61
- f_number: 5.61 to 9.3
- half_field_deg: 36.43 to 14.18
- wavelength_um: 0.5876
- reading: AI

## Description

A standard zoom lens by Canon with a rear converter of five lenses behind it, which spreads the
picture of an APS-C lens over a full frame sensor. The converter starts at surface 26.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.31 | 5.61 | 36.43 | 29.35 | 3.87 | 2.29 | 3.42 | 8.75 | 11.94 |
| 2 | 54.7 | 7.13 | 21.58 | 9.51 | 4.73 | 1.43 | 7.23 | 4.94 | 25.82 |
| 3 | 85.61 | 9.3 | 14.18 | 2 | 4.96 | 1.2 | 10.77 | 1.41 | 41.76 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.201 | 4 | 1.51633 / 64.1 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | 87.093 | 1.6 | 1.62041 / 60.3 |  |
| 4 | 17.794 | 6.69 | air |  |
| 5 | -275.114 | 1.2 | 1.69680 / 55.5 |  |
| 6 | 17.652 | 0.85 | air |  |
| 7 | 18.819 | 3.98 | 1.84666 / 23.9 |  |
| 8 | 40.701 | d8 | air |  |
| 9 | 514.99 | 1.75 | 1.48749 / 70.2 |  |
| 10 | -39.993 | d10 | air |  |
| 11 | -23.24 | 0.8 | 1.62041 / 60.3 |  |
| 12 | -188.681 | d12 | air |  |
| 13 | 38.777 | 3.25 | 1.69680 / 55.5 |  |
| 14 | -29.086 | 0.2 | air |  |
| 15 | 35.964 | 4.28 | 1.48749 / 70.2 |  |
| 16 | -18.478 | 1 | 1.84666 / 23.9 |  |
| 17 | -50.317 | 1 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -33.107 | 2.4 | 1.84666 / 23.9 |  |
| 20 | -11.931 | 1.2 | 1.80100 / 35.0 |  |
| 21 | 59.634 | d21 | air |  |
| 22 | 180.914 | 1.7 | 1.52996 / 55.8 |  |
| 23 | -255.105 | 0.2 | air | asphere |
| 24 | infinity | 3.54 | 1.48749 / 70.2 |  |
| 25 | -22.981 | d25 | air |  |
| 26 | 521.225 | 3.45 | 1.89286 / 20.4 |  |
| 27 | -38.199 | 0.88 | air |  |
| 28 | -33.333 | 1.2 | 1.88300 / 40.8 |  |
| 29 | 22.427 | 6.83 | 1.51742 / 52.4 |  |
| 30 | -137.636 | 0.5 | air |  |
| 31 | -136.354 | 7.39 | 1.49700 / 81.5 |  |
| 32 | -19.188 | 1.2 | 1.85135 / 40.1 |  |
| 33 | -60.077 | 19.89 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 2.3632E-05 | 7.1007E-08 | -1.0968E-09 | 6.2709E-12 |
| 33 | 0 | -1.4393E-05 | 3.2746E-08 | -1.5959E-10 | 2.0959E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.31 | mm | 0.117 | printed | Numerical Value Data 5, tables 5 and 7 in text.md |
| f_2 | focal length | position 2 | 54.7 | mm | 0.219 | printed | Numerical Value Data 5, tables 5 and 7 in text.md |
| f_3 | focal length | position 3 | 85.61 | mm | 0.342 | printed | Numerical Value Data 5, tables 5 and 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints only the converter. Its distance from the main lens follows from the printed
  total lengths with and without the converter: it stands 23.63 mm in front of the image plane of
  the main lens at all three positions.
- The aspheric terms are headed "7th surface", but the star of the table stands at surface 8 of the
  converter. Only there the image is sharp over the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
