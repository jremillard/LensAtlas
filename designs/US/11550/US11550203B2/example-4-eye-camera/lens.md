# Eye tracking lens, 4 elements

- lens: US11550203B2/example-4-eye-camera
- source: US11550203B2
- example: Example 4, line of sight detection system, in text.md
- type: eye tracking lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: -10.75
- f_number: 4.85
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
- Stop: surface 11.
- Aperture: 0.338 mm diameter at the stop.
- Field: image heights up to 0.676.
- Image plane at the printed distance, the last thickness.

| position | setting of the eyepiece (dioptres) | d2 | d8 |
|---|---|---|---|
| 1 | 0 | 1.51 | 2.82 |
| 2 | -1 | 1.87 | 2.46 |
| 3 | 2 | 0.64 | 3.69 |
| 4 | -4 | 3.22 | 1.11 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.83 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | 14.261 | 6.24 | 1.76802 / 49.2 | element 1, asphere |
| 4 | -195.251 | 0.16 | air |  |
| 5 | 16.845 | 2.29 | 1.6355 / 23.9 | element 2, asphere |
| 6 | 5.744 | 3.66 | air | asphere |
| 7 | 14.864 | 4.63 | 1.76802 / 49.2 | element 3, asphere |
| 8 | -61.184 | d8 | air |  |
| 9 | infinity | 18.99 | 1.834 / 37.2 | prism, unfolded |
| 10 | infinity | 0.62 | air |  |
| 11 | 2.598 | 2.08 | 1.49171 / 57.4 | element 4, stop, asphere |
| 12 | -0.88 | 0.62 | air | asphere |
| 13 | infinity | 0.78 | 1.553 / 38 | plate |
| 14 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.8327 | 1.35075E-05 | 3.47912E-07 | -3.03175E-09 | 8.03597E-12 |
| 5 | -7.67553 | -2.56161E-04 | 2.53908E-06 | -1.00591E-08 | 1.25586E-11 |
| 6 | -1.89824 | -3.56772E-05 | 1.35635E-06 | 6.10413E-09 | -6.15443E-11 |
| 7 | -0.701803 | -7.4696E-05 | 5.03229E-07 | -5.88447E-09 | 2.9385E-11 |
| 11 | 4.15727 | -8.4486E-01 | 1.59E+00 | -1.41692E+00 | 4.39711E-01 |
| 12 | -1.29048 | -5.97527E-02 | -6.99486E-02 | 2.43433E-02 | -1.09008E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fu2 | focal length of the last lens |  | 1.67 | mm | 0.02 | printed | lens unit data of example 4 in text.md |
| fu1 | focal length of the lenses between the cover glass and the prism |  | 19.45 | mm | 0.05 | printed | lens unit data of example 4 in text.md |
| f | focal length | position 2 (-1 dioptre) | -10.75 | mm | 0.043 | printed | various data of example 4 in text.md |
| bf | image distance in air from the last curved surface | object at 23 mm, position 2 | 1.13 | mm | 0.12 | printed | various data of example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 1.13 mm for the last distance. It is the printed back focus counted from an
  earlier surface and expressed in air, not the space behind the plate: with it no image forms, and
  the paraxial image of an eye 23 mm in front of surface 1 lies 0.01 mm behind the plate. The last
  distance is set to 0 here.
- The object is the eye. The patent prints an eye point 23 mm from the cover glass for its plots;
  that is taken as the object distance here.
- Real rays from points of the eye up to 6 mm from the axis meet within 4.9 micrometers at an
  image-side aperture of f/4.85.
- Aperture: calculated from the printed F-number, taken as the one at the image.
- Field: the image height is the printed focal length times the tangent of the printed half angle of
  view, 3.6 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
