# Zoom lens, 10 elements, 1 to 7.8 mm, f/1.86 to 2.55

- lens: US5638216A/example-32
- source: US5638216A
- example: Example 32 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.8
- f_number: 1.86 to 2.55
- half_field_deg: 29.1 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 1 to 7.8 mm at f/1.86 to 2.55, with a half field of 29.1 to 4.1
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.86 | 29.1 | 0.17 | 2.26 | 0.71 | 0.39 | 0.2207562 |
| 2 | 2.9 | not given | not given | 1.42 | 1.01 | 0.37 | 0.72 | 0.2305163 |
| 3 | 7.8 | 2.55 | 4.1 | 2.16 | 0.27 | 0.71 | 0.38 | 0.219595 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8897 | 0.1932 | 1.80518 / 25.4 | element 1 |
| 2 | 2.9456 | 0.8977 | 1.60311 / 60.7 | element 2 |
| 3 | -61.6571 | 0.0341 | air |  |
| 4 | 2.815 | 0.5227 | 1.7725 / 49.6 | element 3 |
| 5 | 9.4706 | d5 | air |  |
| 6 | 6.4358 | 0.1136 | 1.804 / 49.6 | element 4 |
| 7 | 1.0032 | 0.3636 | air |  |
| 8 | -1.8795 | 0.1136 | 1.6968 / 55.5 | element 5 |
| 9 | 1.4444 | 0.2045 | air |  |
| 10 | 1.9168 | 0.2386 | 1.84666 / 23.8 | element 6 |
| 11 | 7.6532 | d11 | air |  |
| 12 | infinity | 0.25 | air | stop |
| 13 | 1.58153 | 0.6477 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -19.2196 | d14 | air |  |
| 15 | 1.9545 | 0.1136 | 1.84666 / 23.8 | element 8 |
| 16 | 0.9991 | 0.0295 | air |  |
| 17 | 1.05683 | 0.7727 | 1.60311 / 60.7 | element 9, asphere |
| 18 | -2.62575 | d18 | air | asphere |
| 19 | -4.1195 | 0.1364 | 1.801 / 35 | element 10 |
| 20 | 12.8651 | 0.5227 | air |  |
| 21 | infinity | 0.9091 | 1.51633 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.284974 | -2.23352E-02 | -8.54922E-03 | -3.4106E-03 | 3.09926E-03 |
| 17 | -0.262806 | -9.71989E-03 | 1.7911E-02 | 6.49206E-02 | -1.73419E-02 |
| 18 | -4.95403 | -2.42624E-02 | 8.41309E-03 | 1.40425E-02 | -1.21634E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 32 in text.md |
| f_2 | focal length | position 2 | 2.9 | mm | 0.0116 | printed | Example 32 in text.md |
| f_3 | focal length | position 3 | 7.8 | mm | 0.0312 | printed | Example 32 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00072 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
