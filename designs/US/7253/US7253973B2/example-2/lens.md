# Super telephoto lens, 17 elements, f/5.6

- lens: US7253973B2/example-2
- source: US7253973B2
- example: Numerical Example 2, in text.md
- type: super telephoto lens
- elements: 17
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 784
- f_number: 5.6
- half_field_deg: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A super telephoto lens by Canon Kabushiki Kaisha from the patent "Image-pickup optical system". It
has 17 elements with spherical surfaces only. It is for a single-lens reflex camera and has one
diffractive surface and fluorite-like glass against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.16 | 19.499 | 1.48749 / 70.24 | element 1 |
| 2 | -1163.016 | 72.229 | air |  |
| 3 | 177.935 | 8.274 | 1.48749 / 70.24 | element 2 |
| 4 | 988.698 | 4.361 | air |  |
| 5 | -358.277 | 4 | 1.83481 / 42.71 | element 3 |
| 6 | 256.779 | 0.15 | air |  |
| 7 | 94.821 | 16.037 | 1.48749 / 70.24 | element 4 |
| 8 | -324.716 | 10 | 1.883 / 40.77 | element 5, diffractive |
| 9 | -1293.341 | 10.793 | air |  |
| 10 | 68.212 | 5.3 | 1.43387 / 95.1 | element 6 |
| 11 | 50.302 | 73.745 | air |  |
| 12 | 318.221 | 3.2 | 1.834 / 37.16 | element 7 |
| 13 | 55.715 | 6.047 | 1.84666 / 23.78 | element 8 |
| 14 | 73.93 | 50.366 | air |  |
| 15 | infinity | 26.733 | air | stop |
| 16 | 47.616 | 1.3 | 1.84666 / 23.78 | element 9 |
| 17 | 24.996 | 4.198 | 1.57501 / 41.51 | element 10 |
| 18 | -295.809 | 0.15 | air |  |
| 19 | 80.95 | 3.231 | 1.72151 / 29.23 | element 11 |
| 20 | -123.356 | 1.3 | 1.72916 / 54.68 | element 12 |
| 21 | 33.183 | 3.5 | air |  |
| 22 | -54.791 | 1.3 | 1.72916 / 54.68 | element 13 |
| 23 | 167.423 | 17.016 | air |  |
| 24 | 57.53 | 9.151 | 1.61293 / 37.01 | element 14 |
| 25 | -47.174 | 1.4 | 1.6968 / 55.53 | element 15 |
| 26 | -143.031 | 3.311 | air |  |
| 27 | 375.41 | 3.5 | 1.84666 / 23.78 | element 16 |
| 28 | 32.317 | 10.791 | 1.69895 / 30.13 | element 17 |
| 29 | -123.212 | 31.12 | air |  |
| 30 | infinity | 2 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 60 | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -4.82889E-05 | 2.908E-09 | -1.47575E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 60 | mm | 0.1 | printed | data of Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is surface 8. The text prints the mark "Diffraction plane" beside surface
  1, where the layout of the table was lost. Condition (6) of the patent gives the place: radius
  divided by the distance to the image is 0.957 only for surface 8. With the phase there the image
  falls within 0.04 mm on the printed plane and the axis rays come together within 0.006 mm; on
  surface 1 it would be more than 90 mm off.
- The focal length is not printed. This table gives 784.0 mm; the printed ratios f/fdo and himg/f
  agree with it.
- The text prints the F-number as "1:56", which is 1:5.6 with the point lost.
- C1, C2 and C3 of the text belong to the powers 2, 4 and 6 of the height; order 1, d line.
- The Abbe number of the glass behind surface 28 is printed as 301279.00; it is 30.13 as for the
  same glass in Example 3.
- The table was read by an AI from the text of the patent and traced before it was taken.
