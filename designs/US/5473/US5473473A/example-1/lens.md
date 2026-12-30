# Zoom lens for compact cameras, 2 elements, 35.01 to 49.98 mm, f/13.75 to 11

- lens: US5473473A/example-1
- source: US5473473A
- example: Example 1 in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.01 to 49.98
- f_number: 13.75 to 11
- half_field_deg: 23.4 to 32.6
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for compact cameras by Eastman Kodak Company from the patent "Two element plastic zoom
camera lens". It has 2 elements and 2 aspheric surfaces. The focal length is 35.01 to 49.98 mm at
f/13.75 to 11, with a half field of 23.4 to 32.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm); the Abbe number is printed beside it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.65 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table. Half diagonal of the picture: 21.63.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 49.98 | 13.75 | 23.4 | 4.956 | 54.17 |
| 2 | 41.8 | 12.3 | 27.4 | 8.18 | 48.79 |
| 3 | 35.01 | 11 | 32.6 | 12 | 44.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.53 | 2 | 1.492 / 57.4 | element 1 |
| 2 | 15.721 | d2 | air | asphere |
| 3 | 9.175 | 2.37 | 1.492 / 57.4 | element 2 |
| 4 | 41.59007 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.091 | 2.62E-06 | -3.57E-08 | 0 | 0 |
| 4 | 0 | 3.19E-05 | -7.19E-07 | 3.41E-08 | -7.57E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.98 | mm | 0.3 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 54.17 | mm | 0.35 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 41.8 | mm | 0.3 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.79 | mm | 0.35 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 35.01 | mm | 0.3 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 44.33 | mm | 0.35 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths and back focal lengths are up to 0.5 % longer than the printed ones.
  The printed ones seem to belong to a mean of several wavelengths.
- The half field of the middle position is calculated from the half diagonal of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
