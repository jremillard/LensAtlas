# Copying lens, 9 elements, 100 mm

- lens: US6147815A/working-example-2
- source: US6147815A
- example: TABLE 2 in text.md
- type: copying lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 14.15
- magnification: -0.55506
- wavelength_um: 0.5461
- reading: AI

## Description

A copying lens by Nikon Corporation from the patent "Imaging optical system". It has 9 elements and
diffractive surfaces. The focal length is 100 mm, with a half field of 14.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the e line (546.1 nm),
  first order. At another wavelength λ the path is φ λ / 546.1 nm. A negative C2 focuses.

## System

- Object at a distance of 230.87 from surface 1.
- Stop: not given. Use surface 8. No expected value depends on it.
- Numerical aperture at the object 0.04329.
- Half field: 14.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.981 | 2.57 | 1.554642 / 49.85 | element 1 |
| 2 | 34.949 | 9.41 | 1.654256 / 58.24 | element 2 |
| 3 | 148.781 | 0.22 | air |  |
| 4 | 26.625 | 8.63 | 1.605201 / 65.14 | element 3 |
| 5 | 504.415 | 1.9 | 1.615937 / 44.17 | element 4 |
| 6 | 21.08 | 9.63 | air |  |
| 7 | infinity | 2.57 | 1.460118 / 64.49 | element 5 |
| 8 | infinity | 16.58 | air | diffractive |
| 9 | -18.74 | 1.9 | 1.615937 / 44.17 | element 6 |
| 10 | -167.228 | 8.63 | 1.605482 / 65.14 | element 7 |
| 11 | -27.804 | 0.22 | air |  |
| 12 | -378.334 | 9.41 | 1.654256 / 58.24 | element 8 |
| 13 | -39.298 | 2.57 | 1.554642 / 49.85 | element 9 |
| 14 | -54.799 | 100.84 | air | to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 8 | -0.00010081 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 2 in text.md |
| magnification | magnification |  | -0.55506 |  | 0.003 | printed | TABLE 2 in text.md |
| image_distance | image distance from surface 14 |  | 100.84 | mm | 0.2 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the numerical aperture at the image, 0.078. At the object it is that times the
  magnification.
- The patent prints C2 = -1.0081 x 10^-8 without a unit. The powers printed in the condition table
  (f_DOE / f) and the focal length of 100 mm prove that this belongs to a thin layer with the index
  10001, as the design programs use it. The optical path in mm is therefore 10000 times larger, and
  this is the number in the table here.
- The lens works at a fixed magnification, from 400 to 850 nm.
- Glass indices and Abbe numbers are for the e line (546.1 nm).
- The table was read by an AI from the text of the patent and traced before it was taken.
