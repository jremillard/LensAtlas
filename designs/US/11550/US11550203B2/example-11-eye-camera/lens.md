# Eye tracking lens, 5 elements

- lens: US11550203B2/example-11-eye-camera
- source: US11550203B2
- example: Example 11, line of sight detection system, in text.md
- type: eye tracking lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: -133.49
- f_number: 16.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eye tracking lens by CANON KABUSHIKI KAISHA from the patent "Observation apparatus and image
pickup apparatus having the same". It has 5 elements and six aspheric surfaces. It looks through the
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
- Stop: surface 13.
- Aperture: 0.0936 mm diameter at the stop.
- Field: image heights up to 0.652.
- Image plane at the printed distance, the last thickness.

| position | setting of the eyepiece (dioptres) | d2 | d10 |
|---|---|---|---|
| 1 | 0 | 1.05 | 1.85 |
| 2 | -1 | 1.34 | 1.56 |
| 3 | 2 | 0.5 | 2.4 |
| 4 | -4 | 2.22 | 0.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | 14.988 | 3.62 | 1.5348 / 55.7 | element 1, asphere |
| 4 | 199.217 | 0.2 | air |  |
| 5 | 24.619 | 5.51 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -33.755 | 0.2 | air |  |
| 7 | 30.413 | 2.65 | 1.6355 / 23.9 | element 3 |
| 8 | 5.788 | 3.32 | air | asphere |
| 9 | 9.853 | 5.5 | 1.6935 / 53.2 | element 4, asphere |
| 10 | 804.888 | d10 | air |  |
| 11 | infinity | 5.48 | 1.834 / 37.2 | prism, unfolded |
| 12 | infinity | 0.6 | air |  |
| 13 | 2.498 | 2 | 1.49171 / 57.4 | element 5, stop, asphere |
| 14 | -0.825 | 0.6 | air | asphere |
| 15 | infinity | 0.75 | 1.553 / 38 | plate |
| 16 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.71727E-04 | 1.43175E-07 | 0 | 0 |
| 5 | 0 | 2.1495E-05 | -2.09458E-07 | 0 | 0 |
| 8 | -0.999847 | 1.21742E-04 | 0 | 0 | 0 |
| 9 | 0 | -1.55543E-04 | -1.15473E-06 | 0 | 0 |
| 13 | 4.15727 | -9.50353E-01 | 1.93448E+00 | -1.86456E+00 | 6.25846E-01 |
| 14 | -1.29048 | -6.72136E-02 | -8.51031E-02 | 3.20341E-02 | -1.55152E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fu2 | focal length of the last lens |  | 1.57 | mm | 0.02 | printed | lens unit data of example 11 in text.md |
| fu1 | focal length of the lenses between the cover glass and the prism |  | 16.75 | mm | 0.05 | printed | lens unit data of example 11 in text.md |
| f | focal length | position 2 (-1 dioptre) | -133.49 | mm | 3.4 | printed | various data of example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints 1.03 mm for the last distance. It is the printed back focus counted from an
  earlier surface and expressed in air, not the space behind the plate: with it no image forms, and
  the paraxial image of an eye 23 mm in front of surface 1 lies -0.05 mm behind the plate. The last
  distance is set to 0 here.
- Focal length: the table gives -130.6 mm, the patent prints -133.49. The system is close to one
  without a focal length, so the number depends strongly on the last digits of the table.
- The object is the eye. The patent prints an eye point 23 mm from the cover glass for its plots;
  that is taken as the object distance here.
- Real rays from points of the eye up to 6 mm from the axis meet within 3.2 micrometers at an
  image-side aperture of f/16.5.
- Aperture: calculated from the printed F-number, taken as the one at the image.
- Field: the image height is the printed focal length times the tangent of the printed half angle of
  view, 0.28 degrees.
- Back focus: the patent prints 5.19 mm, but 1 mm (in air) follows from the table, which is also the
  last distance that the table prints.
- The table was read by an AI from the text of the patent and traced before it was taken.
