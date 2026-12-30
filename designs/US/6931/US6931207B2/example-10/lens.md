# Zoom lens, 14 elements, 1 to 6.73 mm, f/2.45 to 3.37

- lens: US6931207B2/example-10
- source: US6931207B2
- example: Example 10 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6.73
- f_number: 2.45 to 3.37
- half_field_deg: 37.1 to 6.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera having the same".
It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 6.73 mm at f/2.45 to 3.37, with
a half field of 37.1 to 6.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a shortest focal length of 1.
- K is printed as the usual conic constant.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.45 | 37.1 | 0.2 | 3.06 | 0.28 | 1.190324 |
| 2 | 2.24 | not given | not given | 2.06 | 1.45 | 1.59 | 1.252299 |
| 3 | 6.73 | 3.37 | 6.4 | 4.53 | 0.4 | 3.51 | 0.9393134 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.901 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 5.482 | 0.72 | 1.603112 / 60.6 | element 2 |
| 3 | 78.169 | 0.03 | air |  |
| 4 | 6.265 | 0.43 | 1.603112 / 60.6 | element 3 |
| 5 | 20.239 | d5 | air |  |
| 6 | 8.498 | 0.15 | 1.772499 / 49.6 | element 4 |
| 7 | 1.322 | 0.58 | air |  |
| 8 | -14.403 | 0.12 | 1.712995 / 53.9 | element 5 |
| 9 | 2.823 | 0.15 | air |  |
| 10 | 4.397 | 0.43 | 1.84666 / 23.9 | element 6, asphere |
| 11 | -3.57 | 0.07 | air | asphere |
| 12 | -2.099 | 0.12 | 1.882997 / 40.8 | element 7 |
| 13 | -6.241 | d13 | air |  |
| 14 | infinity | 0.11 | air | stop |
| 15 | 1.457 | 0.54 | 1.7433 / 49.3 | element 8, asphere |
| 16 | 38.45 | 0.54 | 1.647689 / 33.8 | element 9 |
| 17 | 1.354 | 0.19 | air |  |
| 18 | 7.487 | 0.11 | 1.60342 / 38 | element 10 |
| 19 | 1.4 | 0.62 | 1.43875 / 95 | element 11 |
| 20 | -3.12 | 0.27 | air |  |
| 21 | 2.491 | 0.41 | 1.48749 / 70.2 | element 12 |
| 22 | -72.068 | d22 | air |  |
| 23 | 3.504 | 0.38 | 1.772499 / 49.6 | element 13 |
| 24 | -6.057 | 0.12 | 1.84666 / 23.9 | element 14 |
| 25 | 51.349 | 0.27 | air |  |
| 26 | infinity | 0.32 | 1.51633 / 64.1 | filter |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 3.97923 | 1.51786E-02 | -1.99898E-02 | 2.62113E-03 | -7.06732E-03 |
| 11 | -0.49145 | -8.91258E-03 | -1.67061E-02 | -1.27744E-02 | 5.98699E-03 |
| 15 | -0.468634 | -7.7689E-03 | 7.45369E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 2.24 | mm | 0.00896 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 6.73 | mm | 0.0269 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
