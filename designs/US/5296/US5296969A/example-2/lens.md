# Zoom lens, 12 elements, 6.7 to 50.44 mm, f/1.85 to 2.52

- lens: US5296969A/example-2
- source: US5296969A
- example: Example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 50.44
- f_number: 1.85 to 2.52
- half_field_deg: 25.2 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having a short total
length". It has 12 elements and 2 aspheric surfaces. The focal length is 6.7 to 50.44 mm at f/1.85
to 2.52, with a half field of 25.2 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 1.85 | 25.2 | 0.9 | 16.837 | 5.499 | 4.379 | 1.169344 |
| 2 | 18.383 | 2.04 | 9.7 | 9.913 | 7.824 | 3.288 | 6.59 | 1.169523 |
| 3 | 50.44 | 2.52 | 3.6 | 16.437 | 1.3 | 8.378 | 1.5 | 1.168805 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.49 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 19.7362 | 4.4 | 1.56873 / 63.16 | element 2 |
| 3 | 4430.218 | 0.15 | air |  |
| 4 | 22.7257 | 3 | 1.60311 / 60.7 | element 3 |
| 5 | 116.7742 | d5 | air |  |
| 6 | 115.6858 | 0.7 | 1.7725 / 49.66 | element 4 |
| 7 | 7.0383 | 2.75 | air |  |
| 8 | -9.5163 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 10.6247 | 1.95 | 1.84666 / 23.78 | element 6 |
| 10 | 68.0601 | d10 | air |  |
| 11 | infinity | 1.3 | air | stop |
| 12 | 6.4442 | 5.0467 | 1.58913 / 61.18 | element 7, asphere |
| 13 | -33.9443 | 0.15 | air |  |
| 14 | 13.6111 | 0.7 | 1.84666 / 23.78 | element 8 |
| 15 | 5.6389 | d15 | air |  |
| 16 | 9.1983 | 2.6 | 1.58913 / 61.18 | element 9, asphere |
| 17 | -109.4641 | d17 | air |  |
| 18 | infinity | 1.6 | 1.51633 / 64.15 | element 10 |
| 19 | infinity | 4.4 | 1.54771 / 62.83 | element 11 |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.1946 | -3.2421E-04 | -4.2221E-06 | -3.3795E-09 | -2.12E-09 |
| 16 | -0.0176 | -1.2306E-04 | -2.5845E-06 | -7.5632E-08 | 5.2398E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.0268 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 18.383 | mm | 0.0735 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 50.44 | mm | 0.202 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric term P of the patent is 1 for a sphere, so K = P - 1.
- Misprint corrected: A_8 of surface 12 is printed as -0.33795 x 10^-6 and taken as -0.33795 x
  10^-8. As printed no picture is formed (blur over 1 mm); with it all three settings are sharp
  within 0.03 mm.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0044 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
