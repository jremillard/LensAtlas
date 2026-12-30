# Zoom lens, 11 elements, 1 to 9.53 mm, f/1.4 to 2.4

- lens: US5638216A/example-2
- source: US5638216A
- example: Example 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.53
- f_number: 1.4 to 2.4
- half_field_deg: 27.7 to 3.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 1 to 9.53 mm at f/1.4 to 2.4, with a half field of 27.7 to 3.15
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 27.7 | 0.15 | 3.49 | 1.03 | 0.8791641 |
| 2 | 2.36 | not given | not given | 1.69 | 1.95 | 0.52 | 1.398783 |
| 3 | 9.53 | 2.4 | 3.15 | 3.23 | 0.41 | 1.02 | 0.9319963 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.2547 | 0.1967 | 1.80518 / 25.4 | element 1 |
| 2 | 3.5759 | 1.082 | 1.60311 / 60.7 | element 2 |
| 3 | -30.3231 | 0.0328 | air |  |
| 4 | 2.9832 | 0.4426 | 1.56384 / 60.7 | element 3 |
| 5 | 5.0666 | d5 | air |  |
| 6 | 4.0415 | 0.1311 | 1.7725 / 49.6 | element 4 |
| 7 | 1.1823 | 0.5492 | air |  |
| 8 | -2.0326 | 0.1311 | 1.7725 / 49.6 | element 5 |
| 9 | 2.0326 | 0.1967 | air |  |
| 10 | 2.5979 | 0.2787 | 1.84666 / 23.8 | element 6 |
| 11 | 300.3997 | d11 | air |  |
| 12 | infinity | 0.3279 | air | stop |
| 13 | 2.8881 | 0.7705 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -3.2787 | 0.1639 | 1.713 / 53.8 | element 8 |
| 15 | -6.1181 | d15 | air |  |
| 16 | 4.2912 | 0.1311 | 1.84666 / 23.8 | element 9 |
| 17 | 1.806 | 0.7869 | 1.48749 / 70.2 | element 10 |
| 18 | -3.562 | 0.0246 | air |  |
| 19 | 3.195 | 0.3279 | 1.48749 / 70.2 | element 11 |
| 20 | 9.8816 | 0.9836 | air |  |
| 21 | infinity | 0.6557 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -1.52936E-02 | 5.43699E-04 | -1.40802E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00731 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 2.36 | mm | 0.0172 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 9.53 | mm | 0.0697 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 4 is printed as 22.9832; the first digit is one too many. With 2.9832 the
  focal lengths are 0.994, 2.346 and 9.529 against the printed 1.00, 2.36 and 9.53, with 22.9832
  only 0.72, 1.10 and 2.37.
- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
