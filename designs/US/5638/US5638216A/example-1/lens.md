# Zoom lens, 11 elements, 1 to 9.47 mm, f/1.4 to 2.3

- lens: US5638216A/example-1
- source: US5638216A
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.47
- f_number: 1.4 to 2.3
- half_field_deg: 27.7 to 3.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 1 to 9.47 mm at f/1.4 to 2.3, with a half field of 27.7 to 3.15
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 27.7 | 0.15 | 3.57 | 1.24 | 0.8165099 |
| 2 | 2.31 | not given | not given | 1.73 | 1.99 | 0.79 | 1.271694 |
| 3 | 9.47 | 2.3 | 3.15 | 3.3 | 0.41 | 1.25 | 0.820955 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.603 | 0.1967 | 1.80518 / 25.4 | element 1 |
| 2 | 3.8169 | 1.0328 | 1.60311 / 60.7 | element 2 |
| 3 | -75.7805 | 0.0328 | air |  |
| 4 | 3.4121 | 0.5574 | 1.51633 / 64.2 | element 3 |
| 5 | 8.8864 | d5 | air |  |
| 6 | 4.8227 | 0.1311 | 1.7725 / 49.6 | element 4 |
| 7 | 1.2116 | 0.5492 | air |  |
| 8 | -2.0406 | 0.1311 | 1.6968 / 55.5 | element 5 |
| 9 | 2.0406 | 0.1967 | air |  |
| 10 | 2.5445 | 0.3279 | 1.84666 / 23.8 | element 6 |
| 11 | 27.7549 | d11 | air |  |
| 12 | infinity | 0.3279 | air | stop |
| 13 | 3.0949 | 0.8197 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -4.2972 | 0.1639 | air |  |
| 15 | -5.667 | 0.1639 | 1.70154 / 41.2 | element 8 |
| 16 | -19.0067 | d16 | air |  |
| 17 | 4.3705 | 0.1311 | 1.84666 / 23.8 | element 9 |
| 18 | 1.9434 | 0.918 | 1.48749 / 70.2 | element 10 |
| 19 | -4.467 | 0.0246 | air |  |
| 20 | 3.2347 | 0.4754 | 1.48749 / 70.2 | element 11 |
| 21 | -22.6183 | 0.9836 | air |  |
| 22 | infinity | 0.6557 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -1.32723E-02 | -5.94487E-06 | 3.86631E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 2.31 | mm | 0.00924 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 9.47 | mm | 0.0379 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00077 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
