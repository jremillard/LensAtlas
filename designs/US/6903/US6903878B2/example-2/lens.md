# Zoom lens, 8 elements, 1 to 2 mm, f/2.83 to 4

- lens: US6903878B2/example-2
- source: US6903878B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2
- f_number: 2.83 to 4
- half_field_deg: 33.7 to 18.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
8 elements and 3 aspheric surfaces. The focal length is 1 to 2 mm at f/2.83 to 4, with a half field
of 33.7 to 18.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.83 | 33.7 | 1.08 | 0.63 | 0.93 | 0.48 | 0.1496567 |
| 2 | 1.48 | not given | not given | 0.4 | 0.42 | 1.54 | 0.48 | 0.1430928 |
| 3 | 2 | 4 | 18.45 | 0.32 | 0.02 | 2.2 | 0.48 | 0.1314185 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.625 | 0.21 | 1.6747 / 54.9 | element 1 |
| 2 | 0.891 | 0.19 | air | asphere |
| 3 | 3.196 | 0.1 | 1.72825 / 28.5 | element 2 |
| 4 | 1.381 | 0.16 | air |  |
| 5 | 1.536 | 0.24 | 1.84666 / 23.8 | element 3 |
| 6 | 5.635 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 0.937 | 0.38 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -4.271 | 0.08 | 1.51633 / 64.1 | element 5 |
| 10 | 0.817 | 0.24 | air |  |
| 11 | 3.79 | 0.08 | 1.84666 / 23.8 | element 6 |
| 12 | 0.974 | 0.35 | 1.772499 / 49.6 | element 7 |
| 13 | -3.194 | d13 | air |  |
| 14 | 2.525 | 0.25 | 1.58313 / 59.5 | element 8, asphere |
| 15 | -30.058 | d15 | air |  |
| 16 | infinity | 0.48 | 1.51633 / 64.2 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.4919E-01 | -1.94407E-02 | -2.42737E-01 | -6.80314E-02 |
| 8 | 0 | -9.57609E-02 | -7.26573E-02 | 0 | 0 |
| 14 | 0 | -6.29601E-02 | 2.9765E-02 | -5.15405E-02 | 3.2644E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.011 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 1.48 | mm | 0.011 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 2 | mm | 0.011 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- Misprint corrected: the term A6 of surface 8 is printed as 0.0726573 and taken as -0.0726573. With
  the printed sign the light on the axis is spread over 0.08 to 0.2 at f/3, with a minus sign over
  0.01 to 0.02, and no other single change does as well.
- The table was read by an AI from the text of the patent and traced before it was taken.
