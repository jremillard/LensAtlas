# Wide-angle lens, 7 elements, 18.67301 mm, f/4

- lens: US5923479A/example-6
- source: US5923479A
- example: Example 6 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.67301
- f_number: 4
- half_field_deg: 30.729
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 7
elements and 1 aspheric surface. The focal length is 18.67301 mm at f/4, with a half field of 30.729
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent: a layer without thickness that has the index
  1001 at the d line (587.6 nm) and an Abbe number of -3.45. At another wavelength its index minus 1
  grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.729 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.8593 | 4.2282 | 1.48749 / 70.23 | element 1 |
| 2 | -262.3019 | 0.1067 | air |  |
| 3 | 81.1405 | 1 | 1.62041 / 60.28 | element 2 |
| 4 | 20.1059 | 36.8394 | air |  |
| 5 | 87.8922 | 1.7976 | 1.62041 / 60.28 | element 3 |
| 6 | 20.0396 | 15.0224 | air |  |
| 7 | infinity | 2.7889 | air | stop |
| 8 | -95.535 | 5.1866 | 1.62588 / 35.7 | element 4 |
| 9 | -25.2952 | 40.615 | air |  |
| 10 | 47.4412 | 5.9983 | 1.48749 / 70.23 | element 5 |
| 11 | -71.9294 | 1 | air |  |
| 12 | 103.7271 | 1.4426 | 1.76182 / 26.52 | element 6 |
| 13 | 25.6401 | 1.6215 | air |  |
| 14 | 29.6071 | 5.868 | 1.51742 / 52.43 | element 7 |
| 15 | -76.4578 | 1.7885 | air |  |
| 16 | 1415000 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 17 | infinity | 2 | 1.694 / 56.29 | plate that carries the diffractive surface |
| 18 | infinity | 1.2 | air |  |
| 19 | infinity | 18.5 | 1.51633 / 64.14 | filter or prism block |
| 20 | infinity | 1 | air |  |
| 21 | infinity | 50.5 | 1.6968 / 55.53 | filter or prism block |
| 22 | infinity | 1.4962 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -1 | -3.3649E-10 | 1.0673E-12 | -4.292E-15 | 2.1357E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.67301 | mm | 0.0747 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 1.4962 | mm | 0.11203806 | printed | Example 6 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 6 |  | -18.069 | mm | 0.145 | printed | Example 6 in text.md |
| fg2 | focal length of the rear group, surfaces 8 to 22, with the diffractive surface |  | 46.268 | mm | 0.37 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms of the diffractive surface belong to that layer and set the spacing of its
  lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
