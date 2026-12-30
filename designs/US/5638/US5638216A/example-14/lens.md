# Zoom lens, 9 elements, 1 to 9.5 mm, f/1.8 to 2.4

- lens: US5638216A/example-14
- source: US5638216A
- example: Example 14 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.8 to 2.4
- half_field_deg: 30.65 to 3.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 9.5 mm at f/1.8 to 2.4, with a half field of 30.65 to 3.55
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
| 1 | 1 | 1.8 | 30.65 | 0.15 | 2.97 | 1.33 | 1.57 | 0.2188242 |
| 2 | 3.22 | not given | not given | 1.86 | 1.26 | 0.62 | 2.29 | 0.21317 |
| 3 | 9.5 | 2.4 | 3.55 | 2.86 | 0.26 | 1.33 | 1.57 | 0.2205865 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.3721 | 0.2037 | 1.80518 / 25.4 | element 1 |
| 2 | 3.6898 | 1.0741 | 1.60311 / 60.7 | element 2 |
| 3 | -102.0935 | 0.037 | air |  |
| 4 | 3.2827 | 0.5926 | 1.6968 / 55.5 | element 3 |
| 5 | 9.1512 | d5 | air |  |
| 6 | 5.8526 | 0.0926 | 1.7725 / 49.6 | element 4 |
| 7 | 1.0841 | 0.5241 | air |  |
| 8 | -2.0633 | 0.0926 | 1.6968 / 55.5 | element 5 |
| 9 | 1.7306 | 0.2037 | air |  |
| 10 | 2.2528 | 0.2963 | 1.84666 / 23.8 | element 6 |
| 11 | 17.305 | d11 | air |  |
| 12 | infinity | 0.2037 | air | stop |
| 13 | 2.8223 | 0.537 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -6.0918 | d14 | air |  |
| 15 | 2.7375 | 0.0926 | 1.84666 / 23.8 | element 8 |
| 16 | 1.2898 | 0.059 | air |  |
| 17 | 1.4738 | 0.7222 | 1.58313 / 59.4 | element 9 |
| 18 | -2.9458 | d18 | air | asphere |
| 19 | infinity | 0.9815 | 1.51633 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 2.9248 | -3.1661E-02 | -7.3074E-03 | -6.5265E-03 | 2.5889E-03 |
| 18 | -0.17452 | -5.2192E-03 | -1.4009E-02 | -9.4874E-03 | -1.6398E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 14 in text.md |
| f_2 | focal length | position 2 | 3.22 | mm | 0.0129 | printed | Example 14 in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.038 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle focal length is printed as 3.32; the table gives 3.219 (the image stays in place), so
  3.22 is meant.
- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
