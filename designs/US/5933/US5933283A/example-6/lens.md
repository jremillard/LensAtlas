# Zoom lens, 11 elements, 1 to 10 mm, f/1.84 to 2.65

- lens: US5933283A/example-6
- source: US5933283A
- example: Example 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.84 to 2.65
- half_field_deg: 30.8 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 3 aspheric
surfaces. The focal length is 1 to 10 mm at f/1.84 to 2.65, with a half field of 30.8 to 3.4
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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.84 | 30.8 | 0.17 | 2.42 | 1.49 | 0.7880627 |
| 2 | 5.03 | not given | not given | 1.98 | 0.61 | 0.56 | 1.715503 |
| 3 | 10 | 2.65 | 3.4 | 2.49 | 0.1 | 1.49 | 0.7669619 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.441 | 0.17 | 1.92307 / 18.9 | element 1 |
| 2 | 4.13 | 1.09 | 1.806098 / 41 | element 2 |
| 3 | -19.686 | 0.04 | air |  |
| 4 | 2.971 | 0.55 | 1.785896 / 44.2 | element 3 |
| 5 | 6.043 | d5 | air |  |
| 6 | 5.183 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.938 | 0.49 | air |  |
| 8 | -1.163 | 0.12 | 1.666718 / 48.3 | element 5 |
| 9 | 1.499 | 0.42 | 1.846659 / 23.8 | element 6 |
| 10 | -11.019 | d10 | air |  |
| 11 | 1.418 | 0.61 | 1.583126 / 59.4 | element 7, asphere |
| 12 | -4.314 | 0.17 | air | asphere |
| 13 | infinity | 0.19 | air | stop |
| 14 | 1.64 | 0.12 | 1.922862 / 20.9 | element 8 |
| 15 | 1.107 | d15 | air |  |
| 16 | 1.971 | 0.54 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.734 | 0.12 | 1.846659 / 23.8 | element 10 |
| 18 | -3.505 | 0.18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.2 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.548 | 1.291E-02 | -1.786E-03 | 9.025E-03 | -3.035E-03 |
| 12 | -8.772 | -1.331E-03 | 7.683E-03 | 0 | 0 |
| 16 | -0.07274 | -9.73E-03 | 4.884E-03 | -7.093E-04 | -7.646E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 5.03 | mm | 0.0201 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are in units of the shortest focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
