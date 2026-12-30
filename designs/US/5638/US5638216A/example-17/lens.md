# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.8 to 2.3

- lens: US5638216A/example-17
- source: US5638216A
- example: Example 17 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.8 to 2.3
- half_field_deg: 29.55 to 4.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 7.6 mm at f/1.8 to 2.3, with a half field of 29.55 to 4.25
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 29.55 | 0.13 | 2.37 | 1.15 | 1.42 | 0.1778034 |
| 2 | 2.94 | not given | not given | 1.47 | 1.03 | 0.59 | 1.98 | 0.184299 |
| 3 | 7.6 | 2.3 | 4.25 | 2.25 | 0.25 | 1.15 | 1.42 | 0.1784635 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.324 | 0.1947 | 1.80518 / 25.4 | element 1 |
| 2 | 3.165 | 0.9027 | 1.60311 / 60.7 | element 2 |
| 3 | -87.4342 | 0.0354 | air |  |
| 4 | 2.8222 | 0.5133 | 1.6968 / 55.5 | element 3 |
| 5 | 8.483 | d5 | air |  |
| 6 | 4.9314 | 0.0885 | 1.7725 / 49.6 | element 4 |
| 7 | 0.9856 | 0.4729 | air |  |
| 8 | -1.6895 | 0.0885 | 1.6968 / 55.5 | element 5 |
| 9 | 1.6999 | 0.1593 | air |  |
| 10 | 2.1174 | 0.2655 | 1.84666 / 23.8 | element 6 |
| 11 | 20.3479 | d11 | air |  |
| 12 | infinity | 0.1947 | air | stop |
| 13 | 2.4625 | 0.5133 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -5.2581 | d14 | air |  |
| 15 | 2.597 | 0.0885 | 1.84666 / 23.8 | element 8 |
| 16 | 1.2012 | 0.0524 | air |  |
| 17 | 1.3721 | 0.6903 | 1.58313 / 59.4 | element 9 |
| 18 | -2.552 | d18 | air | asphere |
| 19 | infinity | 0.9381 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 3.1043 | -5.1272E-02 | -1.0953E-02 | -1.5897E-02 | 3.1265E-03 |
| 18 | -0.094375 | -4.8662E-03 | -1.2034E-02 | -2.7018E-02 | -1.2075E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00472 | printed | Example 17 in text.md |
| f_2 | focal length | position 2 | 2.94 | mm | 0.0139 | printed | Example 17 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0359 | printed | Example 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0013 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
