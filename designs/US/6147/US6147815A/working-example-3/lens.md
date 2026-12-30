# Copying lens, 8 elements, 100 mm

- lens: US6147815A/working-example-3
- source: US6147815A
- example: TABLE 3 in text.md
- type: copying lens
- elements: 8
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 12.4
- magnification: -0.31496
- wavelength_um: 0.5461
- reading: AI

## Description

A copying lens by Nikon Corporation from the patent "Imaging optical system". It has 8 elements and
diffractive surfaces. The focal length is 100 mm, with a half field of 12.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the e line (546.1 nm),
  first order. At another wavelength λ the path is φ λ / 546.1 nm. A negative C2 focuses.

## System

- Object at a distance of 347.57 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.03496.
- Half field: 12.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.774 | 9.98 | 1.619921 / 53.73 | element 1 |
| 2 | 384.448 | 0.14 | air |  |
| 3 | 38.023 | 13.6 | 1.747931 / 44.75 | element 2 |
| 4 | 115.85 | 2.89 | 1.762584 / 31.4 | element 3 |
| 5 | 25.794 | 11.15 | air |  |
| 6 | infinity | 2.89 | 1.53235 / 55.92 | element 4 |
| 7 | infinity | 14.04 | air | diffractive |
| 8 | -23.945 | 2.17 | 1.762584 / 31.4 | element 5 |
| 9 | -347.425 | 10.42 | 1.747931 / 44.75 | element 6 |
| 10 | -38.524 | 0.14 | air |  |
| 11 | -178.46 | 11 | 1.748009 / 49.28 | element 7 |
| 12 | -53.957 | 0.28 | air |  |
| 13 | 2687.835 | 7.23 | 1.748009 / 49.28 | element 8 |
| 14 | -183.061 | 79.33 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 |
|---|---|---|
| 7 | -0.000188472 | -7.08689E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 3 in text.md |
| magnification | magnification |  | -0.31496 |  | 0.003 | printed | TABLE 3 in text.md |
| image_distance | image distance from surface 14 |  | 79.33 | mm | 0.2 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the numerical aperture at the image, 0.111. At the object it is that times the
  magnification.
- The patent prints C2 = -1.88472 x 10^-8 and C4 = -7.08689 x 10^-12 without a unit. The powers
  printed in the condition table (f_DOE / f) and the focal length of 100 mm prove that this belongs
  to a thin layer with the index 10001, as the design programs use it. The optical path in mm is
  therefore 10000 times larger, and this is the number in the table here.
- The lens works at a fixed magnification, from 400 to 850 nm.
- Glass indices and Abbe numbers are for the e line (546.1 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
