# Wide-angle lens, 8 elements, 20.05163 mm, f/4.29

- lens: US5923479A/example-1
- source: US5923479A
- example: Example 1 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.05163
- f_number: 4.29
- half_field_deg: 28.9675
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 8
elements and 1 aspheric surface. The focal length is 20.05163 mm at f/4.29, with a half field of
28.9675 degrees.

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
- Half field: 28.9675 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.2263 | 5 | 1.48749 / 70.23 | element 1 |
| 2 | -1132.0115 | 3.0008 | air |  |
| 3 | 81.8445 | 3 | 1.58913 / 61.14 | element 2 |
| 4 | 24.762 | 8.7255 | air |  |
| 5 | 1276.065 | 3 | 1.58913 / 61.14 | element 3 |
| 6 | 24.2932 | 22.5948 | air |  |
| 7 | -645.0758 | 10 | 1.76182 / 26.52 | element 4 |
| 8 | -58.0117 | 11.6142 | air |  |
| 9 | infinity | 2.0098 | air | stop |
| 10 | 29.6045 | 1 | 1.58913 / 61.14 | element 5 |
| 11 | 21.362 | 17.0338 | air |  |
| 12 | 45.219 | 13.3902 | 1.48749 / 70.23 | element 6 |
| 13 | -42.1492 | 6.5373 | air |  |
| 14 | 50.848 | 2.0349 | 1.76182 / 26.52 | element 7 |
| 15 | 25.0239 | 2.4911 | air |  |
| 16 | 34.2647 | 5.8056 | 1.48749 / 70.23 | element 8 |
| 17 | -61.0751 | 1.5603 | air |  |
| 18 | 1536000 | 0 | 1001 / -3.45 | diffractive surface, as a layer of very high index, asphere |
| 19 | infinity | 2 | 1.694 / 56.29 | plate that carries the diffractive surface |
| 20 | infinity | 1.5075 | air |  |
| 21 | infinity | 10 | 1.51633 / 64.14 | filter or prism block |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 50 | 1.58267 / 46.42 | filter or prism block |
| 24 | infinity | 1.5018 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -1 | -1.4932E-10 | -4.773E-13 | 1.0914E-14 | -4.0491E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.05163 | mm | 0.0802 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.5018 | mm | 0.12030978 | printed | Example 1 in text.md |
| fg1 | focal length of the front group, surfaces 1 to 8 |  | -95 | mm | 0.76 | printed | Example 1 in text.md |
| fg2 | focal length of the rear group, surfaces 10 to 24, with the diffractive surface |  | 42.286 | mm | 0.338 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms of the diffractive surface belong to that layer and set the spacing of its
  lines.
- The table was read by an AI from the text of the patent and traced before it was taken.
