# Super telephoto lens, 16 elements, f/5.6

- lens: US7253973B2/example-3
- source: US7253973B2
- example: Numerical Example 3, in text.md
- type: super telephoto lens
- elements: 16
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
has 16 elements with spherical surfaces only. It is for a single-lens reflex camera and has one
diffractive surface and fluorite-like glass against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.976 | 20.678 | 1.48749 / 70.24 | element 1 |
| 2 | -1104.531 | 63.678 | air |  |
| 3 | 109.519 | 15.39 | 1.43387 / 95.1 | element 2 |
| 4 | -1124.991 | 1.896 | air |  |
| 5 | -429.096 | 4 | 1.83481 / 42.71 | element 3 |
| 6 | 171.176 | 27.688 | air |  |
| 7 | 79.413 | 14.795 | 1.43387 / 95.1 | element 4 |
| 8 | 10421.755 | 0.19 | air |  |
| 9 | 46.398 | 5.3 | 1.6968 / 55.53 | element 5 |
| 10 | 39.479 | 54.311 | air |  |
| 11 | 286.973 | 3.2 | 1.883 / 40.77 | element 6 |
| 12 | 32.697 | 3.675 | 1.84666 / 23.78 | element 7, diffractive |
| 13 | 51.152 | 72.076 | air |  |
| 14 | infinity | 10.718 | air | stop |
| 15 | 74.735 | 1.3 | 1.84666 / 23.78 | element 8 |
| 16 | 28.786 | 4.042 | 1.62004 / 36.26 | element 9 |
| 17 | -100.204 | 7.089 | air |  |
| 18 | 102.007 | 3.616 | 1.72825 / 28.46 | element 10 |
| 19 | -43.002 | 1.3 | 1.755 / 52.32 | element 11 |
| 20 | 35.333 | 2.635 | air |  |
| 21 | -61.433 | 1.3 | 1.883 / 40.77 | element 12 |
| 22 | 432.55 | 22.958 | air |  |
| 23 | 72.136 | 10 | 1.69895 / 30.13 | element 13 |
| 24 | -40.769 | 1.4 | 1.84666 / 23.78 | element 14 |
| 25 | -81.046 | 1.439 | air |  |
| 26 | 307.13 | 3.5 | 1.84666 / 23.78 | element 15 |
| 27 | 32.147 | 9.897 | 1.69895 / 30.13 | element 16 |
| 28 | -369.342 | 33.927 | air |  |
| 29 | infinity | 2 | 1.51633 / 64.14 | plane plate |
| 30 | infinity | 60 | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 12 | -1.56689E-04 | -4.11408E-09 | -1.94261E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 60 | mm | 0.1 | printed | data of Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is surface 12. The text prints the mark "Diffraction plane" beside surface
  1, where the layout of the table was lost. Condition (6) of the patent gives the place: radius
  divided by the distance to the image is 0.129 only for surface 12. With the phase there the image
  falls within 0.04 mm on the printed plane and the axis rays come together within 0.006 mm; on
  surface 1 it would be more than 90 mm off.
- The focal length is not printed. This table gives 784.0 mm; the printed ratios f/fdo and himg/f
  agree with it.
- The text prints the F-number as "1:56", which is 1:5.6 with the point lost.
- C1, C2 and C3 of the text belong to the powers 2, 4 and 6 of the height; order 1, d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
