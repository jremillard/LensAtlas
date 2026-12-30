# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.49

- lens: US5638216A/example-27
- source: US5638216A
- example: Example 27 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.85 to 2.49
- half_field_deg: 26.2 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 7.6 mm at f/1.85 to 2.49, with a half field of 26.2 to 3.1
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 26.2 | 0.16 | 2.36 | 0.93 | 0.923928 |
| 2 | 2.97 | not given | not given | 1.51 | 1.02 | 0.35 | 1.504597 |
| 3 | 7.6 | 2.49 | 3.1 | 2.29 | 0.23 | 1.02 | 0.8489342 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.719 | 0.1639 | 1.80518 / 25.4 | element 1 |
| 2 | 3.289 | 0.7377 | 1.60311 / 60.7 | element 2 |
| 3 | -15.845 | 0.0328 | air |  |
| 4 | 2.461 | 0.459 | 1.6935 / 53.2 | element 3 |
| 5 | 5.307 | d5 | air |  |
| 6 | 4.329 | 0.082 | 1.7725 / 49.6 | element 4 |
| 7 | 0.937 | 0.4167 | air |  |
| 8 | -1.504 | 0.082 | 1.6968 / 55.5 | element 5 |
| 9 | 1.791 | 0.1803 | air |  |
| 10 | 2.348 | 0.2295 | 1.84666 / 23.8 | element 6 |
| 11 | -40.324 | d11 | air |  |
| 12 | infinity | 0.1967 | air | stop |
| 13 | 2.521 | 0.541 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -4.353 | d14 | air |  |
| 15 | 3.377 | 0.082 | 1.84666 / 23.8 | element 8 |
| 16 | 1.292 | 0.0207 | air |  |
| 17 | 1.372 | 0.6885 | 1.58313 / 59.4 | element 9 |
| 18 | -2.538 | 0.7705 | air | asphere |
| 19 | infinity | 0.8689 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0.03854 | -3.128E-02 | -1.286E-03 | -4.591E-04 |
| 18 | 0.1331 | -1.383E-03 | 9.41E-03 | -2.994E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00441 | printed | Example 27 in text.md |
| f_2 | focal length | position 2 | 2.97 | mm | 0.0131 | printed | Example 27 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0335 | printed | Example 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The A8 term of surface 18 is printed as -2.994 x 10^2; the lens is only sharp with 10^-2.
- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00088 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
