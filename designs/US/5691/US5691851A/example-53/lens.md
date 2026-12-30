# Zoom lens, 11 elements, 28.67 to 101.27 mm, f/4 to 8.8

- lens: US5691851A/example-53
- source: US5691851A
- example: Example 53 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.67 to 101.27
- f_number: 4 to 8.8
- half_field_deg: 37.05 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 28.67 to 101.27 mm at f/4 to 8.8, with a half field of 37.05 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.67 | 4 | 37.05 | 1.53 | 12.63 | 3.34 | 2.46 | 13.06 | 6.936131 |
| 2 | 53.88 | not given | not given | 1.39 | 8.7 | 6.09 | 4.54 | 4.06 | 32.20417 |
| 3 | 101.27 | 8.8 | 12.05 | 3.05 | 0.8 | 8.23 | 6.34 | 0.79 | 64.54699 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.941 | 2.4 | 1.84666 / 23.8 | element 1 |
| 2 | -448.376 | d2 | air |  |
| 3 | -73.061 | 1.2 | 1.6968 / 55.5 | element 2 |
| 4 | 25.948 | d4 | air |  |
| 5 | 14.694 | 0.9 | 1.84668 / 23.8 | element 3 |
| 6 | 12.457 | 3.5 | 1.48749 / 70.2 | element 4 |
| 7 | -30.104 | 0.9 | 1.84666 / 23.8 | element 5 |
| 8 | -36.674 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -20.078 | 1.67 | 1.7552 / 27.5 | element 6, asphere |
| 11 | -229.674 | d11 | air |  |
| 12 | -492.615 | 1.1 | 1.84666 / 23 | element 7 |
| 13 | 53.475 | 4.8 | 1.8044 / 39.6 | element 8 |
| 14 | -15.75 | d14 | air | asphere |
| 15 | -23.941 | 2.2 | 1.80518 / 25.4 | element 9 |
| 16 | -18.391 | 1.03 | air |  |
| 17 | -23.056 | 1.3 | 1.6968 / 55.5 | element 10 |
| 18 | -31.324 | 2.06 | air |  |
| 19 | -20.656 | 1.4 | 1.7725 / 49.6 | element 11 |
| 20 | 865.263 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 4.18575 | -2.16198E-05 | -1.03282E-08 | -3.75551E-09 |
| 14 | -2.87992 | -7.67224E-05 | 1.92183E-07 | -5.25309E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.67 | mm | 0.115 | printed | Example 53 in text.md |
| f_2 | focal length | position 2 | 53.88 | mm | 0.216 | printed | Example 53 in text.md |
| f_3 | focal length | position 3 | 101.27 | mm | 0.405 | printed | Example 53 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two numbers have lost a part in the print: the radius of surface 5 ("1694") and the thickness d13
  ("80"). With 14.694 and 4.80, both without "4.", all three focal lengths follow within 0.11 %.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0097 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
