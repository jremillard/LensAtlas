# Zoom lens for compact cameras, 2 elements, 34.98 to 49.97 mm, f/11 to 15.71

- lens: US5473473A/example-3
- source: US5473473A
- example: Example 3 in text.md
- type: zoom lens for compact cameras
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 34.98 to 49.97
- f_number: 11 to 15.71
- half_field_deg: 32.54 to 24.18
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for compact cameras by Eastman Kodak Company from the patent "Two element plastic zoom
camera lens". It has 2 elements and 1 aspheric surface. The focal length is 34.98 to 49.97 mm at
f/11 to 15.71, with a half field of 32.54 to 24.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm); the Abbe number is printed beside it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 7.223 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table. Half diagonal of the picture: 21.63.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 34.98 | 11 | 32.54 | 21.357 | 7.67 |
| 2 | 42.02 | 13.22 | 27.2 | 16.05 | 17.42 |
| 3 | 49.97 | 15.71 | 24.18 | 11.859 | 28.42 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -123.036 | 3 | 1.492 / 57.4 | element 1 |
| 2 | -12.6441 | d2 | air |  |
| 3 | -18.1159 | 2 | 1.59 / 30.9 | element 2 |
| 4 | -84.6409 | d4 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 4 | -34.678542 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.98 | mm | 0.3 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.67 | mm | 0.35 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 42.02 | mm | 0.3 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.42 | mm | 0.35 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 49.97 | mm | 0.3 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 28.42 | mm | 0.35 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths and back focal lengths are up to 0.5 % longer than the printed ones.
  The printed ones seem to belong to a mean of several wavelengths.
- The half field of the middle position is calculated from the half diagonal of the picture.
- The film is curved, with a radius of -215.
- The table was read by an AI from the text of the patent and traced before it was taken.
