# Zoom lens for a video or digital camera, 12 elements, 4.4 to 30 mm, f/3.5 to 4.5

- lens: US6867925B1/example-1
- source: US6867925B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 30
- f_number: 3.5 to 4.5
- half_field_deg: 40 to 6.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Konica for a small image sensor, with a half field of 40 degrees at the
short end. Four groups, the first positive and the second negative. 12 elements, 2 aspheric
surfaces.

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

| position | focal length | F-number | half field (deg) | d3 | d11 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 3.5 | 40 | 0.5 | 38.38 | 7.09 | 0.003 |
| 2 | not given | 4.2 | 17 | 8.42 | 14.8 | 12.58 | 0.0018 |
| 3 | 30 | 4.5 | 6.5 | 18.78 | 4.5 | 19.26 | -0.0065 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.262 | 0.7 | 1.84666 / 23.8 | element 1 |
| 2 | 20.919 | 7 | 1.69350 / 53.2 | element 2 |
| 3 | 313.159 | d3 | air | asphere |
| 4 | 47.144 | 0.6 | 1.77250 / 49.6 | element 3 |
| 5 | 8.763 | 3.2 | air |  |
| 6 | 26.248 | 0.6 | 1.77250 / 49.6 | element 4 |
| 7 | 11.242 | 2.5 | air |  |
| 8 | -882.447 | 0.6 | 1.77250 / 49.6 | element 5 |
| 9 | 16.621 | 1.3 | air |  |
| 10 | 15.264 | 2.5 | 1.84666 / 23.8 | element 6 |
| 11 | 84.531 | d11 | air |  |
| 12 | 15.376 | 2 | 1.69350 / 53.2 | element 7 |
| 13 | -73.947 | 0.2 | air | asphere |
| 14 | 11.626 | 3.3 | 1.69680 / 55.5 | element 8 |
| 15 | -13.073 | 0.6 | 1.80610 / 40.9 | element 9 |
| 16 | 12.159 | 1.5 | air |  |
| 17 | 27.815 | 1 | 1.84666 / 23.8 | element 10 |
| 18 | 11.056 | 0.8 | air |  |
| 19 | 77.792 | 1.8 | 1.58913 / 61.2 | element 11 |
| 20 | -15.872 | 2.5 | air |  |
| 21 | 22.825 | 1.8 | 1.48749 / 70.2 | element 12 |
| 22 | -211.742 | d22 | air |  |
| 23 | infinity | 1.75 | 1.54880 / 67.0 | filter or cover plate |
| 24 | infinity | 0.2 | air |  |
| 25 | infinity | 1.75 | 1.51633 / 64.1 | filter or cover plate |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 213.88 | 1.9453E-06 | 1.6679E-08 | 9.1604E-11 | -1.7483E-13 |
| 13 | -4.9447 | 3.3006E-05 | 1.508E-07 | -1.3009E-08 | 7.5894E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.0176 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm between the second and the third lens group and prints its open
  diameter (4.2, 4.2, 6.0 mm at the three positions), but no distance. Surface 12, the first one
  behind it, stands for it here.
- The patent prints a middle focal length of 11.6 mm. The spaces of this position give 11.51 mm,
  close to the 11.5 mm of examples 3 to 5. The image stays in place.
- The image lies on the last surface of the table, the back of the second filter plate, within 0.01
  mm. A cover plate and a filter stand in front of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
