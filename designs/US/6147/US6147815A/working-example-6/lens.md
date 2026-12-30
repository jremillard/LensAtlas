# Copying lens, 8 elements, 100 mm

- lens: US6147815A/working-example-6
- source: US6147815A
- example: TABLE 6 in text.md
- type: copying lens
- elements: 8
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 10.15
- magnification: -0.945
- wavelength_um: 0.5461
- reading: AI

## Description

A copying lens by Nikon Corporation from the patent "Imaging optical system". It has 8 elements and
diffractive surfaces. The focal length is 100 mm, with a half field of 10.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the e line (546.1 nm),
  first order. At another wavelength λ the path is φ λ / 546.1 nm. A negative C2 focuses.

## System

- Object at a distance of 154.08 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.07844.
- Half field: 10.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.425 | 5.17 | 1.73234 / 54.44 | element 1 |
| 2 | 1188.665 | 0.24 | air |  |
| 3 | 36.534 | 8.89 | 1.75844 / 52.09 | element 2 |
| 4 | 98.82 | 6.06 | 1.75457 / 34.81 | element 3 |
| 5 | 26.173 | 11.97 | air |  |
| 6 | infinity | 3.23 | 1.53235 / 55.92 | element 4 |
| 7 | infinity | 12.37 | air | diffractive |
| 8 | -27.511 | 7.43 | 1.75457 / 34.81 | element 5 |
| 9 | -1199 | 9.38 | 1.75844 / 52.09 | element 6 |
| 10 | -41.989 | 1.21 | air |  |
| 11 | -237.755 | 6.46 | 1.79195 / 47.26 | element 7 |
| 12 | -82.333 | 1.61 | air |  |
| 13 | -350.467 | 6.46 | 1.79195 / 47.26 | element 8 |
| 14 | -143.453 | 137.54 | air | to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 7 | -0.000199471 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 6 in text.md |
| magnification | magnification |  | -0.945 |  | 0.003 | printed | TABLE 6 in text.md |
| image_distance | image distance from surface 14 |  | 137.54 | mm | 0.2 | printed | TABLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the numerical aperture at the image, 0.083. At the object it is that times the
  magnification.
- The patent prints C2 = -1.99471 x 10^-8 without a unit. The powers printed in the condition table
  (f_DOE / f) and the focal length of 100 mm prove that this belongs to a thin layer with the index
  10001, as the design programs use it. The optical path in mm is therefore 10000 times larger, and
  this is the number in the table here.
- The lens works at a fixed magnification, from 400 to 850 nm.
- Glass indices and Abbe numbers are for the e line (546.1 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
