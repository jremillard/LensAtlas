# Eye tracking lens, 4 elements

- lens: US11550203B2/example-10-eye-camera
- source: US11550203B2
- example: Example 10, line of sight detection system, in text.md
- type: eye tracking lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: -1.99
- f_number: 4.93
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eye tracking lens by CANON KABUSHIKI KAISHA from the patent "Observation apparatus and image
pickup apparatus having the same". It has 4 elements and six aspheric surfaces. It looks through the
eyepiece of an electronic viewfinder at the eye of the photographer and finds where the eye points.
A small lens behind a prism makes the picture of the eye. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 23 from surface 1.
- Stop: surface 12.
- Aperture: 0.313 mm diameter at the stop.
- Field: image heights up to 0.478.
- Image plane at the printed distance, the last thickness.

| position | setting of the eyepiece (dioptres) | d2 | d8 |
|---|---|---|---|
| 1 | 0 | 1.45 | 2.72 |
| 2 | -1 | 1.8 | 2.36 |
| 3 | 2 | 0.62 | 3.55 |
| 4 | -4 | 3.09 | 1.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | 13.712 | 6 | 1.76802 / 49.2 | element 1, asphere |
| 4 | -187.742 | 0.15 | air |  |
| 5 | 16.198 | 2.2 | 1.6355 / 23.9 | element 2, asphere |
| 6 | 5.523 | 3.52 | air | asphere |
| 7 | 14.293 | 4.45 | 1.76802 / 49.2 | element 3, asphere |
| 8 | -58.83 | d8 | air |  |
| 9 | infinity | 40 | 1.834 / 37.2 | prism, unfolded |
| 10 | infinity | 0.1 | air |  |
| 11 | infinity | 0.5 | air |  |
| 12 | 2.498 | 2 | 1.49171 / 57.4 | element 4, stop, asphere |
| 13 | -0.825 | 0.6 | air | asphere |
| 14 | infinity | 0.75 | 1.553 / 38 | plate |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.8327 | 1.51941E-05 | 4.23288E-07 | -3.98958E-09 | 1.14377E-11 |
| 5 | -7.67553 | -2.88147E-04 | 3.08918E-06 | -1.32371E-08 | 1.78749E-11 |
| 6 | -1.89824 | -4.0132E-05 | 1.6502E-06 | 8.03262E-09 | -8.75967E-11 |
| 7 | -0.701803 | -8.40229E-05 | 6.12255E-07 | -7.74356E-09 | 4.1824E-11 |
| 12 | 4.15727 | -9.50353E-01 | 1.93448E+00 | -1.86456E+00 | 6.25846E-01 |
| 13 | -1.29048 | -6.72136E-02 | -8.51031E-02 | 3.20341E-02 | -1.55152E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fu2 | focal length of the last lens |  | 1.57 | mm | 0.02 | printed | lens unit data of example 10 in text.md |
| fu1 | focal length of the lenses between the cover glass and the prism |  | 18.7 | mm | 0.05 | printed | lens unit data of example 10 in text.md |
| f | focal length | position 2 (-1 dioptre) | -1.99 | mm | 0.008 | printed | various data of example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 0.99 mm for the last distance. It is the printed back focus counted from an
  earlier surface and expressed in air, not the space behind the plate: with it no image forms, and
  the paraxial image of an eye 23 mm in front of surface 1 lies -0.09 mm behind the plate. The last
  distance is set to 0 here.
- The object is the eye. The patent prints an eye point 23 mm from the cover glass for its plots;
  that is taken as the object distance here.
- Real rays from points of the eye up to 2 mm from the axis meet within 4.2 micrometers at an
  image-side aperture of f/4.93.
- Aperture: calculated from the printed F-number, taken as the one at the image.
- Field: the image height is the printed focal length times the tangent of the printed half angle of
  view, 13.5 degrees.
- The table counts surfaces 9, 11, 12 and so on. The missing number is closed up here.
- Back focus: the patent prints 0.24 mm, but 0.99 mm (in air) follows from the table, which is also
  the last distance that the table prints.
- The table was read by an AI from the text of the patent and traced before it was taken.
