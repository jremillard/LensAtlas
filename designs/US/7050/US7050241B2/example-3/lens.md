# Zoom lens, 10 elements, 4.7997 to 13.9193 mm, f/2.544 to 5.2

- lens: US7050241B2/example-3
- source: US7050241B2
- example: Example 3, table 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7997 to 13.9193
- f_number: 2.544 to 5.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image-taking lens apparatus". It has 10
elements and 4 aspheric surfaces. The focal length is 4.7997 to 13.9193 mm at f/2.544 to 5.2. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 4.7997 | 2.544 | 14.39 | 0.741 | 8.555 | 0.5111961 |
| 2 | 8.1596 | 3.6166 | 7.741 | 11.037 | 4.908 | 0.492423 |
| 3 | 13.9193 | 5.2 | 2.4 | 20.534 | 0.752 | 0.5490692 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.19959 | 11.5 | 1.53048 / 56.7018 | element 1, asphere |
| 2 | infinity | 2 | air |  |
| 3 | -6.94605 | 0.6 | 1.77283 / 48.6148 | element 2 |
| 4 | -79.47022 | 0.01 | 1.514 / 42.8333 | element 3 |
| 5 | -79.47022 | 4.932696 | 1.816126 / 25.4634 | element 4 |
| 6 | -14.0335 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 5.72466 | 3.940024 | 1.592115 / 60.9284 | element 5, asphere |
| 9 | 50.7932 | 0.01 | 1.514 / 42.8333 | element 6 |
| 10 | 50.79329 | 0.6 | 1.737847 / 27.9073 | element 7 |
| 11 | 5.60823 | 0.75164 | air |  |
| 12 | 13.6623 | 1.412774 | 1.7522 / 51.6472 | element 8 |
| 13 | -26.26359 | d13 | air |  |
| 14 | -8.38476 | 0.8 | 1.64952 / 41.9333 | element 9 |
| 15 | -18.00652 | 0.1 | air |  |
| 16 | 11.98366 | 2.5 | 1.522664 / 65.8574 | element 10, asphere |
| 17 | -13.74814 | d17 | air | asphere |
| 18 | infinity | 0.3 | 1.48749 / 70.44 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.775628 | 1.078E-04 | 8.526E-07 | -1.555E-08 | 8.623E-11 |
| 8 | 0.892077 | -9.209E-04 | -3.718E-05 | -2.418E-08 | -1.703E-07 |
| 16 | 0 | 9.13E-04 | 1.674E-05 | 3.462E-06 | -2.609E-08 |
| 17 | 0 | 1.163E-03 | 4.338E-05 | 4.831E-07 | 3E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7997 | mm | 0.0192 | printed | Example 3, table 3 in text.md |
| f_2 | focal length | position 2 | 8.1596 | mm | 0.0326 | printed | Example 3, table 3 in text.md |
| f_3 | focal length | position 3 | 13.9193 | mm | 0.0557 | printed | Example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
