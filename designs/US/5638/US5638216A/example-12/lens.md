# Zoom lens, 10 elements, 1 to 9.9 mm, f/1.6 to 2.5

- lens: US5638216A/example-12
- source: US5638216A
- example: Example 12 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.9
- f_number: 1.6 to 2.5
- half_field_deg: 29.55 to 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 1 to 9.9 mm at f/1.6 to 2.5, with a half field of 29.55 to 3.25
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 29.55 | 0.15 | 3.5 | 1.57 | 0.6982034 |
| 2 | 3.23 | not given | not given | 2.2 | 1.45 | 0.89 | 1.383154 |
| 3 | 9.9 | 2.5 | 3.25 | 3.4 | 0.25 | 1.57 | 0.7078163 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.1319 | 0.2301 | 1.84666 / 23.8 | element 1 |
| 2 | 4.4324 | 1.0088 | 1.51633 / 64.2 | element 2 |
| 3 | -17.0161 | 0.0354 | air |  |
| 4 | 3.3388 | 0.5133 | 1.6968 / 55.5 | element 3 |
| 5 | 7.0422 | d5 | air |  |
| 6 | 5.5115 | 0.1239 | 1.7725 / 49.6 | element 4 |
| 7 | 1.1516 | 0.5142 | air |  |
| 8 | -2.0636 | 0.1239 | 1.6968 / 55.5 | element 5 |
| 9 | 1.9461 | 0.1947 | air |  |
| 10 | 2.5188 | 0.3009 | 1.84666 / 23.8 | element 6 |
| 11 | -92.4364 | d11 | air |  |
| 12 | infinity | 0.1947 | air | stop |
| 13 | 4.1011 | 0.5487 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -5.0902 | d14 | air |  |
| 15 | 5.7893 | 0.1062 | 1.84666 / 23.8 | element 8 |
| 16 | 1.8449 | 0.6195 | 1.51633 / 64.2 | element 9 |
| 17 | -9.7958 | 0.0265 | air |  |
| 18 | 4.5354 | 0.4425 | 1.49831 / 65 | element 10 |
| 19 | -3.7448 | 1.2389 | air |  |
| 20 | infinity | 0.885 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 3.01451 | -1.89148E-02 | 3.26722E-03 | -5.27768E-03 | 2.01088E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00437 | printed | Example 12 in text.md |
| f_2 | focal length | position 2 | 3.23 | mm | 0.0141 | printed | Example 12 in text.md |
| f_3 | focal length | position 3 | 9.9 | mm | 0.0433 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00085 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
