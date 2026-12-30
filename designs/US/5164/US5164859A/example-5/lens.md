# Zoom lens, 9 elements, 28.9 to 68 mm, f/3.5 to 8.2

- lens: US5164859A/example-5
- source: US5164859A
- example: Example 5 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 68
- f_number: 3.5 to 8.2
- half_field_deg: 37.9 to 18
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system for use with a compact
camera having a wide coverage of angles". It has 9 elements and 2 aspheric surfaces. The focal
length is 28.9 to 68 mm at f/3.5 to 8.2, with a half field of 37.9 to 18 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 28.9 | 3.5 | 37.9 | 9.05 | 8.5 |
| 2 | 50 | 6 | 24 | 3.5 | 30.15 |
| 3 | 68 | 8.2 | 18 | 1.49 | 48.61 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -150.93 | 1.2 | 1.73077 / 40.5 | element 1 |
| 2 | 30.579 | 2.81 | air | asphere |
| 3 | -17.266 | 1.1 | 1.83481 / 42.7 | element 2 |
| 4 | -35.533 | 0.2 | air |  |
| 5 | 43.23 | 6.9 | 1.68893 / 31.1 | element 3 |
| 6 | -34.06 | 1.39 | air |  |
| 7 | 20.054 | 4.17 | 1.48749 / 70.2 | element 4 |
| 8 | -11.261 | 1.2 | 1.84666 / 23.8 | element 5 |
| 9 | -18.1 | 2 | air |  |
| 10 | -47.706 | 1.35 | 1.49176 / 57.4 | element 6 |
| 11 | -24.144 | d11 | air | asphere |
| 12 | -28.017 | 2.63 | 1.80518 / 25.4 | element 7 |
| 13 | -15.358 | 1.59 | air |  |
| 14 | -18.08 | 1.35 | 1.83481 / 42.7 | element 8 |
| 15 | -40.859 | 3.57 | air |  |
| 16 | -11.044 | 1.4 | 1.8061 / 40.9 | element 9 |
| 17 | -37.661 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 5.3606109E-05 | 6.7837264E-08 | 7.8976837E-09 |
| 11 | 0 | 3.1364516E-05 | 4.0451026E-07 | -5.3872249E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.5 | mm | 0.13 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 30.15 | mm | 0.13 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.61 | mm | 0.13 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the diaphragm between the front part 1F (surfaces 1 to 9) and the plastic lens
  1R (surfaces 10 and 11) of the first group. Its distance is not printed; the middle of the space
  is used.
- The aspheric terms alpha_4, alpha_6 and alpha_8 are of 4th, 6th and 8th order; no conic constant
  is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
