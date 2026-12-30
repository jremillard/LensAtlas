# Projection lens, 6 elements, 97.38 to 197.32 mm, f/2.8 to 4.3

- lens: US7292395B2/embodiment-1
- source: US7292395B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: index at 546.1 nm
- configurations: 2
- object: infinity
- focal_length_mm: 97.38 to 197.32
- f_number: 2.8 to 4.3
- half_field_deg: 37.5 to 20.5
- wavelength_um: 0.5461
- reading: AI

## Description

A projection lens by Fujinon Corporation from the patent "Dual-focus switchable lens". It has 6
elements and four aspheric surfaces. The focal length is 97.38 to 197.32 mm at f/2.8 to 4.3. The
lens switches between two focal lengths: one group moves from one place to the other. The light
comes from the long side, the picture chip is behind the glass block. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 97.38 | 2.8 | 37.5 | 110.86 | 64.47 |
| 2 | 197.32 | 4.3 | 20.5 | 23.27 | 152.01 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11399.69 | 20.24 | 1.80417 / 40.1 | element 1, asphere |
| 2 | 85.99 | 33.99 | air | asphere |
| 3 | 104.97 | 35.78 | 1.92207 / 19.3 | element 2 |
| 4 | 146.05 | d4 | air |  |
| 5 | infinity | -8.1 | air | stop |
| 6 | 78.7 | 70.03 | 1.75455 / 52.5 | element 3 |
| 7 | -78.7 | 11.74 | 1.80441 / 25.7 | element 4 |
| 8 | 287.4 | 7.61 | air |  |
| 9 | 72.93 | 12.14 | 1.51035 / 56.1 | element 5, asphere |
| 10 | 71.99 | d10 | air | asphere |
| 11 | 310.31 | 32.38 | 1.84555 / 24.1 | element 6 |
| 12 | -1556.78 | 20 | air |  |
| 13 | infinity | 10.12 | 1.5168 / 64.2 | plane glass block |
| 14 | infinity | 13.95 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 44.26008 | 3.75484E-06 | 1.20343E-06 | -2.24293E-08 | -3.63794E-11 | 8.36121E-12 | -1.61544E-13 | 1.38167E-15 | -4.57422E-18 |
| 2 | -1.19411 | -7.14084E-06 | 2.89317E-06 | -7.72677E-08 | 9.54519E-10 | 9.51291E-12 | -4.77554E-13 | 5.71432E-15 | -2.43865E-17 |
| 9 | -12.96262 | 0 | 3.13464E-06 | 0 | -4.68546E-09 | 0 | 1.44703E-12 | 0 | -2.95463E-16 |
| 10 | -4.68709 | 0 | 1.90194E-06 | 0 | -1.83504E-09 | 0 | -4.66091E-13 | 0 | 4.44571E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 97.38 | mm | 0.2 | printed | the lines under Table 1 in text.md |
| f_2 | focal length | position 2 | 197.32 | mm | 0.2 | printed | the lines under Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.95 | mm | 0.35 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.95 | mm | 0.35 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed K is 1 plus the usual conic constant, so 1 is subtracted here. The text shows the
  formula only as an image; on the axis at full opening the rays of the long position come together
  within 0.07 mm in this reading and within 1.8 mm in the other (short position: 0.31 and 0.13 mm).
- The stop lies behind surface 6 (thickness -8.1).
- Terms of odd order are printed for surfaces 1 and 2.
- Image height in the patent: 75.7 mm. The indices are for the e line, the Abbe numbers for the d
  line.
- The table was read by an AI from the text of the patent and traced before it was taken.
