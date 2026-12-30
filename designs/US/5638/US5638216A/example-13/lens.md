# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.8 to 2.1

- lens: US5638216A/example-13
- source: US5638216A
- example: Example 13 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.8 to 2.1
- half_field_deg: 30.65 to 4.45
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 7.6 mm at f/1.8 to 2.1, with a half field of 30.65 to 4.45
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
| 1 | 1 | 1.8 | 30.65 | 0.14 | 2.48 | 1.06 | 1.39 | 0.1790502 |
| 2 | 2.93 | not given | not given | 1.53 | 1.08 | 0.55 | 1.91 | 0.1793454 |
| 3 | 7.6 | 2.1 | 4.45 | 2.35 | 0.26 | 1.06 | 1.39 | 0.1853711 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.723 | 0.2037 | 1.80518 / 25.4 | element 1 |
| 2 | 3.4459 | 1.1296 | 1.60311 / 60.7 | element 2 |
| 3 | -91.4821 | 0.037 | air |  |
| 4 | 2.9278 | 0.5926 | 1.6968 / 55.5 | element 3 |
| 5 | 8.0833 | d5 | air |  |
| 6 | 5.4613 | 0.0926 | 1.7725 / 49.6 | element 4 |
| 7 | 1.0525 | 0.5123 | air |  |
| 8 | -1.9518 | 0.0926 | 1.6968 / 55.5 | element 5 |
| 9 | 1.6605 | 0.2037 | air |  |
| 10 | 2.187 | 0.2778 | 1.84666 / 23.8 | element 6 |
| 11 | 13.473 | d11 | air |  |
| 12 | infinity | 0.2037 | air | stop |
| 13 | 2.5325 | 0.5 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -5.507 | d14 | air |  |
| 15 | 2.587 | 0.0926 | 1.84666 / 23.8 | element 8 |
| 16 | 1.2129 | 0.0574 | air |  |
| 17 | 1.395 | 0.6852 | 1.58313 / 59.4 | element 9 |
| 18 | -2.5629 | d18 | air | asphere |
| 19 | infinity | 0.9815 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 2.9673 | -4.5657E-02 | -1.1328E-02 | -1.2529E-02 | 3.7822E-03 |
| 18 | -0.12148 | -4.2022E-03 | -1.584E-02 | -1.938E-02 | -3.6156E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 13 in text.md |
| f_2 | focal length | position 2 | 2.93 | mm | 0.0117 | printed | Example 13 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0016 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
