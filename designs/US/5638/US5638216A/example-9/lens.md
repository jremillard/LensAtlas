# Zoom lens, 11 elements, 1 to 7.51 mm, f/1.7 to 2.2

- lens: US5638216A/example-9
- source: US5638216A
- example: Example 9 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.51
- f_number: 1.7 to 2.2
- half_field_deg: 27.7 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 1 to 7.51 mm at f/1.7 to 2.2, with a half field of 27.7 to 4 degrees.
The table gives 3 positions.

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
| 1 | 1 | 1.7 | 27.7 | 0.11 | 2.6 | 0.67 | 0.5697603 |
| 2 | 1.58 | not given | not given | 0.81 | 1.9 | 0.44 | 0.7932371 |
| 3 | 7.51 | 2.2 | 4 | 2.46 | 0.25 | 1.03 | 0.2001882 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.4167 | 0.175 | 1.80518 / 25.4 | element 1 |
| 2 | 3.2697 | 0.6625 | 1.62299 / 58.2 | element 2 |
| 3 | -26.3164 | 0.025 | air |  |
| 4 | 2.7402 | 0.4875 | 1.6968 / 55.5 | element 3 |
| 5 | 7.2417 | d5 | air |  |
| 6 | 9.7829 | 0.125 | 1.7725 / 49.6 | element 4 |
| 7 | 0.9925 | 0.3792 | air |  |
| 8 | -3.2264 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 1.551 | 0.125 | air |  |
| 10 | 1.751 | 0.3125 | 1.84666 / 23.8 | element 6 |
| 11 | 11.1848 | d11 | air |  |
| 12 | infinity | 0.1875 | air | stop |
| 13 | 2.3717 | 0.6625 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -2.7237 | 0.2474 | air |  |
| 15 | -4.8652 | 0.1125 | 1.69895 / 30.1 | element 8 |
| 16 | -809.5881 | d16 | air |  |
| 17 | 17.9351 | 0.3206 | 1.48749 / 70.2 | element 9 |
| 18 | -4.6554 | 0.0188 | air |  |
| 19 | 1.9707 | 0.125 | 1.80518 / 25.4 | element 10 |
| 20 | 0.9722 | 0.4335 | 1.60311 / 60.7 | element 11 |
| 21 | 10.3091 | 0.75 | air |  |
| 22 | infinity | 0.7462 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -2.75955E-02 | -8.29204E-03 | 3.08326E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0048 | printed | Example 9 in text.md |
| f_2 | focal length | position 2 | 1.58 | mm | 0.00758 | printed | Example 9 in text.md |
| f_3 | focal length | position 3 | 7.51 | mm | 0.036 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0015 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
