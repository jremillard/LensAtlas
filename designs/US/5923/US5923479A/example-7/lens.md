# Wide-angle lens, 8 elements, 17.9036 mm, f/2.8

- lens: US5923479A/example-7
- source: US5923479A
- example: Example 7 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.9036
- f_number: 2.8
- half_field_deg: 31.7985
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 8
elements and 1 aspheric surface. The focal length is 17.9036 mm at f/2.8, with a half field of
31.7985 degrees.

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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7985 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.3421 | 10 | 1.48749 / 70.23 | element 1 |
| 2 | -6242.3757 | 4 | air |  |
| 3 | 66.8152 | 4 | 1.62041 / 60.28 | element 2 |
| 4 | 22.7627 | 8.3857 | air |  |
| 5 | -2437.7114 | 1.2 | 1.62041 / 60.28 | element 3 |
| 6 | 26.0886 | 31.012 | air |  |
| 7 | 290.8099 | 4.8634 | 1.76182 / 26.52 | element 4 |
| 8 | -71.7994 | 18.0538 | air |  |
| 9 | infinity | 2.0102 | air | stop |
| 10 | 31.9519 | 1.8011 | 1.72 / 41.99 | element 5 |
| 11 | 21.9036 | 17.0037 | air |  |
| 12 | 42.5728 | 13.3054 | 1.48749 / 70.23 | element 6 |
| 13 | -45.4334 | 1.001 | air |  |
| 14 | 47.3546 | 1.2 | 1.76182 / 26.52 | element 7 |
| 15 | 26.4927 | 1.9232 | air |  |
| 16 | 36.7707 | 6.3849 | 1.48749 / 70.23 | element 8 |
| 17 | -61.1527 | 1.5 | air |  |
| 18 | 1699000 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 19 | infinity | 2 | 1.694 / 56.29 | plate that carries the diffractive surface |
| 20 | infinity | 1.5015 | air |  |
| 21 | infinity | 10 | 1.51633 / 64.14 | filter or prism block |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 50 | 1.58267 / 46.42 | filter or prism block |
| 24 | infinity | 1.5167 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -1 | -2.3963E-10 | 1.1382E-13 | -6.2685E-17 | 1.2423E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.9036 | mm | 0.0716 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 1.5167 | mm | 0.1074216 | printed | Example 7 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 8 |  | -153.342 | mm | 1.23 | printed | Example 7 in text.md |
| fg2 | focal length of the rear group, surfaces 10 to 24, with the diffractive surface |  | 40.311 | mm | 0.322 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms of the diffractive surface belong to that layer and set the spacing of its
  lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
