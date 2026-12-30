# Copying lens, 7 elements, 100 mm

- lens: US6147815A/working-example-4
- source: US6147815A
- example: TABLE 4 in text.md
- type: copying lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 14.85
- magnification: -0.63457
- wavelength_um: 0.5461
- reading: AI

## Description

A copying lens by Nikon Corporation from the patent "Imaging optical system". It has 7 elements and
diffractive surfaces. The focal length is 100 mm, with a half field of 14.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the e line (546.1 nm),
  first order. At another wavelength λ the path is φ λ / 546.1 nm. A negative C2 focuses.

## System

- Object at a distance of 212.5 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.05521.
- Half field: 14.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.792 | 11.35 | 1.654256 / 40.06 | element 1 |
| 2 | 168.629 | 0.2 | air |  |
| 3 | 26.231 | 8.67 | 1.605482 / 60.39 | element 2 |
| 4 | 261.056 | 1.85 | 1.610741 / 40.06 | element 3 |
| 5 | 20.934 | 8.05 | air |  |
| 6 | infinity | 2.37 | 1.460118 / 64.49 | element 4 |
| 7 | infinity | 18.54 | air | diffractive |
| 8 | -18.838 | 1.85 | 1.615937 / 40.06 | element 5 |
| 9 | -132.453 | 8.67 | 1.605482 / 60.39 | element 6 |
| 10 | -28.544 | 0.2 | air |  |
| 11 | -214.596 | 8.98 | 1.654256 / 40.06 | element 7 |
| 12 | -47.191 | 109.3 | air | to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 7 | -0.000136243 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 4 in text.md |
| magnification | magnification |  | -0.63457 |  | 0.003 | printed | TABLE 4 in text.md |
| image_distance | image distance from surface 12 |  | 109.3 | mm | 0.5 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the numerical aperture at the image, 0.087. At the object it is that times the
  magnification.
- The patent prints C2 = -1.36243 x 10^-8 without a unit. The powers printed in the condition table
  (f_DOE / f) and the focal length of 100 mm prove that this belongs to a thin layer with the index
  10001, as the design programs use it. The optical path in mm is therefore 10000 times larger, and
  this is the number in the table here.
- The lens works at a fixed magnification, from 400 to 850 nm.
- Glass indices and Abbe numbers are for the e line (546.1 nm).
- The thickness of surface 7 is printed as 1.54. Used here: 18.54, with one lost digit. Then focal
  length, magnification and image distance all follow (printed 100, -0.63457 and 109.30); with 1.54
  the focal length is 89.7.
- The table was read by an AI from the text of the patent and traced before it was taken.
