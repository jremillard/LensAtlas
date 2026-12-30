# Super telephoto lens, 18 elements, f/5.6

- lens: US7253973B2/example-1
- source: US7253973B2
- example: Numerical Example 1, in text.md
- type: super telephoto lens
- elements: 18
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
has 18 elements with spherical surfaces only. It is for a single-lens reflex camera and has one
diffractive surface and fluorite-like glass against color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.709 | 19.772 | 1.48749 / 70.24 | element 1 |
| 2 | -1914.31 | 76.479 | air |  |
| 3 | 117.091 | 15.496 | 1.43387 / 95.1 | element 2 |
| 4 | -880.797 | 5.203 | air |  |
| 5 | -370.906 | 4 | 1.83481 / 42.71 | element 3 |
| 6 | 168.693 | 4.406 | air |  |
| 7 | 86.311 | 14.614 | 1.48749 / 70.24 | element 4 |
| 8 | 3790.412 | 0.426 | air |  |
| 9 | 47.56 | 5.5 | 1.48749 / 70.24 | element 5 |
| 10 | 42.322 | 22.977 | air |  |
| 11 | 219.209 | 3.6 | 1.883 / 40.77 | element 6 |
| 12 | 51.566 | 10 | 1.5927 / 35.31 | element 7, diffractive |
| 13 | 331.125 | 53.03 | air |  |
| 14 | 214.624 | 3.2 | 1.84666 / 23.78 | element 8 |
| 15 | 341.843 | 6.961 | 1.883 / 40.77 | element 9 |
| 16 | 59.457 | 48.596 | air |  |
| 17 | infinity | 12.601 | air | stop |
| 18 | 49.695 | 1.3 | 1.84666 / 23.78 | element 10 |
| 19 | 23.534 | 5 | 1.62004 / 36.26 | element 11 |
| 20 | -269.332 | 2.279 | air |  |
| 21 | 125.381 | 5.5 | 1.71736 / 29.52 | element 12 |
| 22 | -54.221 | 1.3 | 1.755 / 52.32 | element 13 |
| 23 | 35.909 | 2.72 | air |  |
| 24 | -50.755 | 1.3 | 1.7725 / 49.6 | element 14 |
| 25 | 311.894 | 17.033 | air |  |
| 26 | 61.596 | 5.5 | 1.883 / 40.77 | element 15 |
| 27 | 45.622 | 6.869 | 1.62004 / 36.26 | element 16 |
| 28 | -184.65 | 2.972 | air |  |
| 29 | 248.756 | 3.5 | 1.84666 / 23.78 | element 17 |
| 30 | 37.32 | 10.692 | 1.6727 / 32.1 | element 18 |
| 31 | -79.415 | 29.174 | air |  |
| 32 | infinity | 2 | 1.51633 / 64.14 | plane plate |
| 33 | infinity | 60 | air |  |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 12 | -6.00886E-05 | -1.33138E-09 | -7.51923E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 60 | mm | 0.1 | printed | data of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is surface 12. The text prints the mark "Diffraction plane" beside surface
  1, where the layout of the table was lost. Condition (6) of the patent gives the place: radius
  divided by the distance to the image is 0.177 only for surface 12. With the phase there the image
  falls within 0.04 mm on the printed plane and the axis rays come together within 0.006 mm; on
  surface 1 it would be more than 90 mm off.
- The focal length is not printed. This table gives 784.0 mm; the printed ratios f/fdo and himg/f
  agree with it.
- The text prints the F-number as "1:56", which is 1:5.6 with the point lost.
- C1, C2 and C3 of the text belong to the powers 2, 4 and 6 of the height; order 1, d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
