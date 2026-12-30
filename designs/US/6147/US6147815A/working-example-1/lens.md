# Copying lens, 7 elements, 100 mm

- lens: US6147815A/working-example-1
- source: US6147815A
- example: TABLE 1 in text.md
- type: copying lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 15.65
- magnification: -1.223
- wavelength_um: 0.5461
- reading: AI

## Description

A copying lens by Nikon Corporation from the patent "Imaging optical system". It has 7 elements and
diffractive surfaces. The focal length is 100 mm, with a half field of 15.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the e line (546.1 nm),
  first order. At another wavelength λ the path is φ λ / 546.1 nm. A negative C2 focuses.

## System

- Object at a distance of 128.13 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.10151.
- Half field: 15.65 degrees.
- Image plane: the paraxial image of the object, with the diffractive surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.435 | 8.28 | 1.77621 / 49.39 | element 1 |
| 2 | 453.628 | 3.92 | air |  |
| 3 | 34.675 | 10.45 | 1.72055 / 47.8 | element 2 |
| 4 | 113.343 | 2.61 | 1.677648 / 31.93 | element 3 |
| 5 | 25.024 | 11.33 | air |  |
| 6 | infinity | 6.53 | 1.460118 / 64.49 | element 4 |
| 7 | infinity | 11.33 | air | diffractive |
| 8 | -25.024 | 2.61 | 1.677648 / 31.93 | element 5 |
| 9 | -113.343 | 10.45 | 1.72055 / 47.8 | element 6 |
| 10 | -34.675 | 3.92 | air |  |
| 11 | -453.628 | 8.28 | 1.77621 / 49.39 | element 7 |
| 12 | -75.435 | 169.1451 | air | to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 7 | -0.000173008 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 1 in text.md |
| magnification | magnification |  | -1.223 |  | 0.003 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the numerical aperture at the image, 0.083. At the object it is that times the
  magnification.
- The patent prints C2 = -1.73008 x 10^-8 without a unit. The powers printed in the condition table
  (f_DOE / f) and the focal length of 100 mm prove that this belongs to a thin layer with the index
  10001, as the design programs use it. The optical path in mm is therefore 10000 times larger, and
  this is the number in the table here.
- The lens works at a fixed magnification, from 400 to 850 nm.
- Glass indices and Abbe numbers are for the e line (546.1 nm).
- Focal length and magnification follow from the table. The printed last distance of 166.65 does
  not: the picture lies 169.15 behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
