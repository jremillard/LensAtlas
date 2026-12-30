# Rigid endoscope, complete, 90 degrees, with a diffractive surface

- lens: US11067788B2/example-9
- source: US11067788B2
- example: Example 9 in text.md
- type: endoscope, complete
- elements: 33
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: AI

## Description

Complete optics of a rigid endoscope: window and objective, three relay lenses in the tube and an
eyepiece. By OLYMPUS CORPORATION, from the patent "Bright relay optical system, and optical system
for rigid endoscope and rigid endoscope using the same". The objective makes a small picture, the
relays carry it along the tube, and the doctor looks at it through the eyepiece or puts a camera
there.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of
  0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um). A negative C2
  focuses.

## System

- Object at a distance of 50 from surface 1.
- Stop: surface 23.
- Entrance pupil diameter 0.782.
- Half field: 44.9 degrees.
- No image: the light leaves nearly parallel. The last thickness is the distance to the pupil of the
  eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.769 / 64.15 | window, element 1 |
| 2 | infinity | 0.2 | air | window |
| 3 | 4.434 | 0.93 | 1.8061 / 40.92 | element 2 |
| 4 | 1.026 | 1.47 | air |  |
| 5 | infinity | 5.25 | 1.8061 / 40.95 | prism block, element 3 |
| 6 | infinity | 0 | 1.8061 / 40.92 | prism block, element 4 |
| 7 | infinity | 11.08 | 1.8061 / 40.92 | prism block, element 5 |
| 8 | -6.675 | 0.97 | air |  |
| 9 | infinity | 1.82 | 1.497 / 81.54 | element 6 |
| 10 | -6.45 | 0.68 | 1.85026 / 32.27 | element 7 |
| 11 | -11.281 | 3.36 | air |  |
| 12 | 44.277 | 2.75 | 1.85478 / 24.8 | element 8 |
| 13 | 6.371 | 10.97 | 1.497 / 81.54 | element 9 |
| 14 | -12.247 | 6.84 | air |  |
| 15 | infinity | 4.49 | air | image of the objective |
| 16 | 19.018 | 26.45 | 1.58913 / 61.14 | element 10 |
| 17 | infinity | 7.4 | air |  |
| 18 | 23.893 | 2.67 | 1.51633 / 64.14 | element 11 |
| 19 | -10.169 | 3.84 | 1.883 / 40.76 | element 12 |
| 20 | -20.508 | 2.57 | air |  |
| 21 | infinity | 1 | 1.63387 / 23.38 | element 13 |
| 22 | infinity | 1 | 1.69534 / 36.44 | element 14, diffractive |
| 23 | infinity | 2.57 | air | stop |
| 24 | 20.508 | 3.84 | 1.883 / 40.76 | element 15 |
| 25 | 10.169 | 2.67 | 1.51633 / 64.14 | element 16 |
| 26 | -23.893 | 7.4 | air |  |
| 27 | infinity | 26.45 | 1.58913 / 61.14 | element 17 |
| 28 | -19.018 | 4.49 | air |  |
| 29 | infinity | 5.24 | air | intermediate image |
| 30 | 19.018 | 26.45 | 1.58913 / 61.14 | element 18 |
| 31 | infinity | 7.4 | air |  |
| 32 | 23.893 | 2.67 | 1.51633 / 64.14 | element 19 |
| 33 | -10.169 | 3.84 | 1.883 / 40.76 | element 20 |
| 34 | -20.508 | 3.57 | air |  |
| 35 | infinity | 3.57 | air |  |
| 36 | 20.508 | 3.84 | 1.883 / 40.76 | element 21 |
| 37 | 10.169 | 2.67 | 1.51633 / 64.14 | element 22 |
| 38 | -23.893 | 7.4 | air |  |
| 39 | infinity | 26.45 | 1.58913 / 61.14 | element 23 |
| 40 | -19.018 | 5.24 | air |  |
| 41 | infinity | 5.24 | air | intermediate image |
| 42 | 19.018 | 26.45 | 1.58913 / 61.14 | element 24 |
| 43 | infinity | 7.4 | air |  |
| 44 | 23.893 | 2.67 | 1.51633 / 64.14 | element 25 |
| 45 | -10.169 | 3.84 | 1.883 / 40.76 | element 26 |
| 46 | -20.508 | 3.57 | air |  |
| 47 | infinity | 3.57 | air |  |
| 48 | 20.508 | 3.84 | 1.883 / 40.76 | element 27 |
| 49 | 10.169 | 2.67 | 1.51633 / 64.14 | element 28 |
| 50 | -23.893 | 7.4 | air |  |
| 51 | infinity | 26.45 | 1.58913 / 61.14 | element 29 |
| 52 | -19.018 | 5.24 | air |  |
| 53 | infinity | 16 | air | intermediate image |
| 54 | 49.886 | 2.47 | 1.43875 / 94.93 | element 30 |
| 55 | -21.219 | 4.26 | air |  |
| 56 | 177.76 | 1.48 | 2.0033 / 28.27 | element 31 |
| 57 | 17.667 | 8.61 | 1.67003 / 47.23 | element 32 |
| 58 | -21.624 | 4.77 | air |  |
| 59 | infinity | 3 | 1.76819 / 71.7 | element 33 |
| 60 | infinity | 10.5 | air | to the pupil of the eye, to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 22 | -0.0009680988 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fOB | focal length of the objective | surfaces 1 to 14 | 3.01 | mm | 0.01 | printed | Example 9 in text.md |
| z1 | place of the image of the objective behind surface 14 | object 50 in front of surface 1 | 6.84 | mm | 0.05 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints no object distance. The distance of 50 comes from US11079588B2, which prints it
  for the same kind of endoscope.
- The patent describes the diffractive surface as a thin layer of index 1001 with the radius
  516476.236. The optical path here is 1000 times that shape: C2 = -1000 / (2 radius).
- The chief ray at the printed half field of 44.9 degrees makes an image of the height 2.10, less
  than f tan w = 3.06: the strong barrel distortion usual in endoscopes. It leaves the eyepiece at
  5.01 degrees and passes the printed pupil plane, 10.5 behind the last surface, 0.14 from the axis.
- The light leaves the eyepiece as if it came from about 1 m in front of the eye (-1 dioptre), the
  usual setting. The images of the objective and of the relays lie within 0.06 of the planes 15, 29,
  41, 53.
- The patent also prints 23.27 for the focal length of the eyepiece and 3.06 for the whole. The
  eyepiece in the table has 24.25. The light leaves it as expected, so the table is right.
- The patent prints NA 0.13 for the whole endoscope. This is the aperture at the image of the
  objective and in the relays. It gives an entrance pupil of 0.782 mm and a beam of 3.7 mm radius at
  the stop, which agrees with the printed 7.4 mm of the diffractive surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
