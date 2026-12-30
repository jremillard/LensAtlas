# Eye tracking lens, 5 elements

- lens: US11550203B2/example-5-eye-camera
- source: US11550203B2
- example: Example 5, line of sight detection system, in text.md
- type: eye tracking lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: 2.92
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eye tracking lens by CANON KABUSHIKI KAISHA from the patent "Observation apparatus and image
pickup apparatus having the same". It has 5 elements and five aspheric surfaces. It looks through
the eyepiece of an electronic viewfinder at the eye of the photographer and finds where the eye
points. A small lens behind a prism makes the picture of the eye. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 23 from surface 1.
- Stop: surface 13.
- Aperture: 0.604 mm diameter at the stop.
- Field: image heights up to 0.433.
- Image plane at the printed distance, the last thickness.

| position | setting of the eyepiece (dioptres) | d2 | d10 |
|---|---|---|---|
| 1 | 0 | 2.11 | 1.2 |
| 2 | -1 | 1.77 | 1.54 |
| 3 | 2 | 0.5 | 2.81 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | -202.682 | 3 | 1.76802 / 49.2 | element 1, asphere |
| 4 | 128.381 | 0.5 | air |  |
| 5 | 10.149 | 5.49 | 1.76802 / 49.2 | element 2, asphere |
| 6 | 100.513 | 0.81 | air |  |
| 7 | 77.355 | 3 | 1.6355 / 23.9 | element 3 |
| 8 | 6.247 | 3.18 | air | asphere |
| 9 | 11.214 | 5.33 | 1.76802 / 49.2 | element 4, asphere |
| 10 | -45.774 | d10 | air |  |
| 11 | infinity | 19.14 | 1.65844 / 50.9 | prism, unfolded |
| 12 | infinity | 0.6 | air |  |
| 13 | 2.212 | 2 | 1.58306 / 30.2 | element 5, stop |
| 14 | -1.41 | 1.1 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.00393E-04 | -2.3279E-06 | 1.55572E-08 | -4.4031E-11 |
| 5 | -0.972705 | -2.12458E-04 | 1.8492E-06 | -9.0805E-09 | 1.93848E-11 |
| 8 | -0.695456 | -5.9139E-04 | 4.13474E-06 | -2.54986E-08 | -5.8197E-12 |
| 9 | -0.151121 | -2.3714E-04 | 7.84258E-07 | -3.54325E-09 | -1.94097E-11 |
| 14 | -0.937044 | -1.73405E-02 | 2.56245E-02 | 4.3626E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fu2 | focal length of the last lens |  | 1.85 | mm | 0.02 | printed | lens unit data of example 5 in text.md |
| fu1 | focal length of the lenses between the cover glass and the prism |  | 18.72 | mm | 0.05 | printed | lens unit data of example 5 in text.md |
| bf | image distance in air from the last curved surface | object at 23 mm, position 2 | 1.1 | mm | 0.12 | printed | various data of example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the patent prints 10.2 mm, but the table gives -9.506 mm. The system is close to one
  without a focal length, so this number says little. The printed image distance follows from the
  table for an eye 23 mm in front of surface 1, and real rays are sharp there.
- The object is the eye. The patent prints an eye point 23 mm from the cover glass for its plots;
  that is taken as the object distance here.
- Real rays from points of the eye up to 6 mm from the axis meet within 18 micrometers at an
  image-side aperture of f/2.92.
- Aperture: calculated from the printed F-number, taken as the one at the image.
- Field: the image height is the printed focal length times the tangent of the printed half angle of
  view, 2.43 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
