# Eye tracking lens, 4 elements

- lens: US11550203B2/example-3-eye-camera
- source: US11550203B2
- example: Example 3, line of sight detection system, in text.md
- type: eye tracking lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -43.99
- f_number: 8.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eye tracking lens by CANON KABUSHIKI KAISHA from the patent "Observation apparatus and image
pickup apparatus having the same". It has 4 elements and four aspheric surfaces. It looks through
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
- Stop: surface 11.
- Aperture: 0.232 mm diameter at the stop.
- Field: image heights up to 1.23.
- Image plane at the printed distance, the last thickness.

| position | setting of the eyepiece (dioptres) | d2 | d8 |
|---|---|---|---|
| 1 | 0 | 1.16 | 1.98 |
| 2 | -1 | 1.58 | 1.56 |
| 3 | 2 | 0.8 | 2.33 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51633 / 64.1 | cover glass |
| 2 | infinity | d2 | air |  |
| 3 | 16.724 | 5.27 | 1.85135 / 40.1 | element 1, asphere |
| 4 | -36.577 | 1.12 | air |  |
| 5 | -33.437 | 2.65 | 1.6355 / 23.9 | element 2 |
| 6 | 7.971 | 3.47 | air | asphere |
| 7 | 19.285 | 5.11 | 1.85135 / 40.1 | element 3, asphere |
| 8 | -24.766 | d8 | air |  |
| 9 | infinity | 18.56 | 1.65844 / 50.9 | prism, unfolded |
| 10 | infinity | 0.6 | air |  |
| 11 | 9.803 | 2 | 1.58306 / 30.2 | element 4, stop |
| 12 | -1.331 | 1.79 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -8.37321E-05 | -4.91699E-08 | 0 |
| 6 | -0.7143 | -2.40436E-04 | 0 | 0 |
| 7 | 0 | -6.65184E-05 | 0 | 0 |
| 12 | -15.5871 | -6.60841E-01 | 9.71729E-01 | -5.71702E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fu2 | focal length of the last lens |  | 2.15 | mm | 0.02 | printed | lens unit data of example 3 in text.md |
| fu1 | focal length of the lenses between the cover glass and the prism |  | 19.28 | mm | 0.05 | printed | lens unit data of example 3 in text.md |
| f | focal length | position 2 (-1 dioptre) | -43.99 | mm | 0.56 | printed | various data of example 3 in text.md |
| bf | image distance in air from the last curved surface | object at 23 mm, position 2 | 1.79 | mm | 0.12 | printed | various data of example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the table gives -43.51 mm, the patent prints -43.99. The system is close to one
  without a focal length, so the number depends strongly on the last digits of the table.
- The object is the eye. The patent prints an eye point 23 mm from the cover glass for its plots;
  that is taken as the object distance here.
- Real rays from points of the eye up to 6 mm from the axis meet within 5.1 micrometers at an
  image-side aperture of f/8.89.
- Aperture: calculated from the printed F-number, taken as the one at the image.
- Field: the image height is the printed focal length times the tangent of the printed half angle of
  view, 1.6 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
