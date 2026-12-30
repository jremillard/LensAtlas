# Zoom lens, 13 elements, 30 to 100 mm, f/3.6 to 8.2

- lens: US5691851A/example-7
- source: US5691851A
- example: Example 7 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30 to 100
- f_number: 3.6 to 8.2
- half_field_deg: 35.8 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 2 aspheric
surfaces. The focal length is 30 to 100 mm at f/3.6 to 8.2, with a half field of 35.8 to 12.2
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d5 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30 | 3.6 | 35.8 | 1.5 | 5.91 | 2.58 | 13.77 | 5.476571 |
| 2 | 55.05 | not given | not given | 1.59 | 5.83 | 14.76 | 5.15 | 24.15571 |
| 3 | 100 | 8.2 | 12.2 | 6.33 | 1.08 | 27.74 | 1.23 | 49.25038 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -228.47 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | -61.62 | 1.2 | 1.6968 / 55.5 | element 2 |
| 3 | 60.27 | d3 | air |  |
| 4 | 300.46 | 1.3 | 1.65844 / 50.9 | element 3 |
| 5 | 47.91 | d5 | air |  |
| 6 | 32.9 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 22.76 | 3.2 | 1.48749 / 70.2 | element 5 |
| 8 | -264.26 | 0.3 | air |  |
| 9 | 34.66 | 2.5 | 1.60311 / 60.7 | element 6 |
| 10 | -148.49 | d10 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | -18.05 | 0.87 | 1.64769 / 33.8 | element 7 |
| 13 | -63.03 | 2 | air |  |
| 14 | -167.3 | 0.7 | 1.48749 / 70.2 | element 8 |
| 15 | 46.92 | 1.8 | 1.84666 / 23.8 | element 9 |
| 16 | -49.81 | 5.17 | air |  |
| 17 | 36.08 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 14.3 | 5.6 | 1.58313 / 59.4 | element 11 |
| 19 | -24.31 | d19 | air | asphere |
| 20 | -19.49 | 3.6 | 1.84666 / 23.8 | element 12 |
| 21 | -16.47 | 4.5 | air |  |
| 22 | -16.05 | 1.5 | 1.7725 / 49.6 | element 13, asphere |
| 23 | 185.92 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.676 | 1.7138E-05 | 7.38E-08 | -1.15E-09 |
| 22 | 0 | 1.69E-05 | 3.53E-08 | -1.8E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30 | mm | 0.12 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 55.05 | mm | 0.22 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two powers of ten are not as printed. A4 of surface 19 is printed as 1.7138 x 10^-8; with 10^-5
  the light in the middle of the picture meets twenty-five times better at the long end. A8 of
  surface 22 is printed as -1.80 x 10^-8, with which no light reaches the edge of the picture; with
  10^-10 the edge is sharp at both ends.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
