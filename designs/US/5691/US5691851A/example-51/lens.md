# Zoom lens, 13 elements, 24.7 to 90.98 mm, f/2.98 to 8.2

- lens: US5691851A/example-51
- source: US5691851A
- example: Example 51 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 90.98
- f_number: 2.98 to 8.2
- half_field_deg: 41.2 to 13.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements and 2 aspheric
surfaces. The focal length is 24.7 to 90.98 mm at f/2.98 to 8.2, with a half field of 41.2 to 13.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 2.98 | 41.2 | 9.5 | 1.8 | 2.82 | 10.27 | 6.561068 |
| 2 | 46.02 | not given | not given | 5.96 | 4.47 | 1.94 | 4.11 | 25.03628 |
| 3 | 90.98 | 8.2 | 13.4 | 0.72 | 7.08 | 0.51 | 1.04 | 56.7817 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -104.26 | 1.3 | 1.77249 / 49.6 | element 1 |
| 2 | 19.96 | 4.15 | air |  |
| 3 | 29.74 | 2.5 | 1.80518 / 25.4 | element 2, asphere |
| 4 | 79.44 | d4 | air |  |
| 5 | 37.82 | 1 | 1.80518 / 25.4 | element 3 |
| 6 | 17.82 | 3.1 | 1.48749 / 70.2 | element 4 |
| 7 | -233.5 | 0.2 | air |  |
| 8 | 20.69 | 3 | 1.58312 / 59.4 | element 5 |
| 9 | -56.63 | d9 | air |  |
| 10 | -22.65 | 1 | 1.71999 / 50.3 | element 6 |
| 11 | 32.13 | 2.5 | 1.68893 / 31.1 | element 7 |
| 12 | -58.66 | d12 | air |  |
| 13 | infinity | 1.1 | air | stop |
| 14 | 308.63 | 1.8 | 1.80518 / 25.4 | element 8 |
| 15 | -47.03 | 0.12 | air | asphere |
| 16 | 105.42 | 1.1 | 1.84665 / 23.8 | element 9 |
| 17 | 20.15 | 3.9 | 1.48749 / 70.2 | element 10 |
| 18 | -19.14 | d18 | air |  |
| 19 | -71 | 2.2 | 1.80518 / 25.4 | element 11 |
| 20 | -29.06 | 0.66 | air |  |
| 21 | -45.05 | 1.3 | 1.80609 / 41 | element 12 |
| 22 | 298.42 | 4.2 | air |  |
| 23 | -15.06 | 1.5 | 1.69679 / 55.5 | element 13 |
| 24 | -716.5 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.522E-06 | 0 |
| 15 | -14.98 | 8.561E-06 | 8.532E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | Example 51 in text.md |
| f_2 | focal length | position 2 | 46.02 | mm | 0.184 | printed | Example 51 in text.md |
| f_3 | focal length | position 3 | 90.98 | mm | 0.364 | printed | Example 51 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 3 is printed as -1.522 x 10^-6. With the plus sign the light meets fifty times
  better at the long end and two to three times better at the edge of the picture at the short end,
  so that is used.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
