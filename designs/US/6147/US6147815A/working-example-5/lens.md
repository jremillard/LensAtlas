# Copying lens, 7 elements, 100 mm

- lens: US6147815A/working-example-5
- source: US6147815A
- example: TABLE 5 in text.md
- type: copying lens
- elements: 7
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 9.8
- magnification: -1.173
- wavelength_um: 0.5461
- reading: AI

## Description

A copying lens by Nikon Corporation from the patent "Imaging optical system". It has 7 elements and
diffractive surfaces. The focal length is 100 mm, with a half field of 9.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the e line (546.1 nm),
  first order. At another wavelength λ the path is φ λ / 546.1 nm. A negative C2 focuses.

## System

- Object at a distance of 146.05 from surface 1.
- Stop: not given. Use surface 7. No expected value depends on it.
- Numerical aperture at the object 0.10205.
- Half field: 9.8 degrees.
- Image plane: the paraxial image of the object, with the diffractive surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.708 | 6.44 | 1.73234 / 54.44 | element 1 |
| 2 | 6978.164 | 0.26 | air |  |
| 3 | 37.078 | 13.02 | 1.75844 / 52.09 | element 2 |
| 4 | 197.36 | 3.15 | 1.75457 / 34.81 | element 3 |
| 5 | 26.658 | 8.16 | air |  |
| 6 | infinity | 5.26 | 1.53235 / 55.92 | element 4 |
| 7 | infinity | 13.29 | air | diffractive |
| 8 | -25.524 | 4.34 | 1.75457 / 34.81 | element 5 |
| 9 | -83.849 | 6.84 | 1.75844 / 52.09 | element 6 |
| 10 | -34.347 | 1.31 | air |  |
| 11 | -368.88 | 13.94 | 1.79195 / 47.26 | element 7 |
| 12 | -75.807 | 162.6569 | air | to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 7 | -0.000175864 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE 5 in text.md |
| magnification | magnification |  | -1.173 |  | 0.003 | printed | TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the numerical aperture at the image, 0.087. At the object it is that times the
  magnification.
- The patent prints C2 = -1.75864 x 10^-8 without a unit. The powers printed in the condition table
  (f_DOE / f) and the focal length of 100 mm prove that this belongs to a thin layer with the index
  10001, as the design programs use it. The optical path in mm is therefore 10000 times larger, and
  this is the number in the table here.
- The lens works at a fixed magnification, from 400 to 850 nm.
- Glass indices and Abbe numbers are for the e line (546.1 nm).
- Focal length and magnification follow from the table. The printed last distance of 45.19 does not:
  the picture lies 162.66 behind the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
