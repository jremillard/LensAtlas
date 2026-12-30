# Small projection lens for display glasses, 9 mm, embodiment 1

- lens: US12809172B2/embodiment-1
- source: US12809172B2
- example: Tables 1 and 2 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.0
- f_number: 2.0
- half_field_deg: 25.0
- wavelength_um: 0.5876
- reading: AI

## Description

Six lenses for the projector in the temple of display glasses, with a filter plate in front of the
display. By Samsung Electronics Co., Ltd., from the patent "Projection lens optical system,
projection device employing the same, and wearable device".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.135 | 1.154 | 1.883 / 40.7 | element 1, asphere |
| 2 | -7.95 | -0.144 | air | asphere |
| 3 | infinity | 0.537 | air | stop |
| 4 | 12.5 | 0.3 | 1.7 / 27.42 | element 2, asphere |
| 5 | 1.952 | 0.7894 | air | asphere |
| 6 | 7.78 | 1.5 | 1.732 / 54.11 | element 3, asphere |
| 7 | -7.726 | 1.391 | air | asphere |
| 8 | -2.272 | 0.378 | 1.899 / 21.3 | element 4, asphere |
| 9 | -2.719 | 1.58 | air | asphere |
| 10 | -3.276 | 0.351 | 1.478 / 69.45 | element 5 |
| 11 | -17.023 | 0.05 | air |  |
| 12 | 34.86 | 2.309 | 1.885 / 40.02 | element 6 |
| 13 | -8.21 | 0.404 | air |  |
| 14 | infinity | 0.11 | 1.517 / 64.17 | element 7 |
| 15 | infinity | 0.722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -5.754 | 1.8E-03 | -7.5E-04 | 3.97E-04 | -2.13E-04 | 7.68E-05 | -1.8E-05 | 2.63E-06 | -2.15E-07 | 7.5E-09 |
| 2 | -0.207 | 2.02E-02 | -8.61E-03 | 3.62E-03 | -1.22E-03 | 2.91E-04 | -4.45E-05 | 3.88E-06 | -1.4E-07 | -7.88E-10 |
| 4 | -2.557 | -2.26E-02 | 1.63E-02 | -8.42E-03 | 3.19E-03 | -8.8E-04 | 1.68E-04 | -2.06E-05 | 1.41E-06 | -3.92E-08 |
| 5 | -4.721 | -3.74E-03 | 1.07E-02 | -7.06E-03 | 3.04E-03 | -9.5E-04 | 2.09E-04 | -2.97E-05 | 2.41E-06 | -8.33E-08 |
| 6 | -48.141 | 9.21E-03 | -2.39E-03 | 9.42E-04 | -2.3E-04 | 3.5E-05 | -4.76E-06 | 8.57E-07 | -1.08E-07 | 5.29E-09 |
| 7 | -0.144 | -1.12E-03 | 7.08E-04 | -3.27E-04 | 1.26E-04 | -3E-05 | 2E-06 | 4.49E-07 | -8.47E-08 | 4.04E-09 |
| 8 | -3.114 | -6.25E-03 | 5.48E-03 | -1.45E-03 | 1.01E-04 | 3.34E-05 | -1.57E-05 | 3.24E-06 | -3.28E-07 | 1.28E-08 |
| 9 | -4.062 | -5.87E-03 | 6.44E-03 | -2.49E-03 | 8.03E-04 | -2.2E-04 | 3.94E-05 | -4.31E-06 | 2.55E-07 | -6.27E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 9 | mm | 0.045 | printed | Tables 1 and 2 in text.md |
| image | distance of the image from the last surface | object at infinity | 0.722 | mm | 0.02 | printed | Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image follows with the object at infinity.
- At f/2 the rays of the pupil edge miss the image by up to 1 mm. The aspheric terms are printed
  with three digits and nearly cancel each other at the edge: other values that round to the same
  print change this error by as much. Up to f/2.5 the table is sharp.
- The patent says the image is 4.40 mm "in a diagonal direction". With 25 degrees half field the
  picture reaches about 4.2 mm from the axis, so 4.40 seems to be the half diagonal.
- The table prints -0.0295 behind the image plane, a shift of focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
