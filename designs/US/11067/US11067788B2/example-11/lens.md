# Rigid endoscope, complete, 88 degrees, with a diffractive surface

- lens: US11067788B2/example-11
- source: US11067788B2
- example: Example 11 in text.md
- type: endoscope, complete
- elements: 35
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 43.99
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
- Entrance pupil diameter 0.736.
- Half field: 43.99 degrees.
- No image: the light leaves nearly parallel. The last thickness is the distance to the pupil of the
  eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.769 / 64.15 | window, element 1 |
| 2 | infinity | 0.2 | air | window |
| 3 | 4.245 | 0.93 | 1.8061 / 40.92 | element 2 |
| 4 | 1.011 | 1.46 | air |  |
| 5 | infinity | 5.25 | 1.8061 / 40.95 | prism block, element 3 |
| 6 | infinity | 0 | 1.8061 / 40.92 | prism block, element 4 |
| 7 | infinity | 10.01 | 1.8061 / 40.92 | prism block, element 5 |
| 8 | -6.225 | 0.96 | air |  |
| 9 | -20.942 | 1.34 | 1.834 / 37.16 | element 6 |
| 10 | 15.378 | 3 | 1.497 / 81.54 | element 7 |
| 11 | -7.897 | 5.82 | air |  |
| 12 | 22.118 | 2.66 | 1.84666 / 23.78 | element 8 |
| 13 | 6.545 | 9.64 | 1.497 / 81.54 | element 9 |
| 14 | -14.451 | 6.68 | air |  |
| 15 | infinity | 4.51 | air | image of the objective |
| 16 | 19.983 | 24.47 | 1.58913 / 61.14 | element 10 |
| 17 | infinity | 8.78 | air |  |
| 18 | 29.777 | 2.56 | 1.6516 / 58.55 | element 11 |
| 19 | -10.574 | 3.34 | 1.883 / 40.76 | element 12 |
| 20 | -28.548 | 3.79 | air |  |
| 21 | infinity | 1 | 1.63387 / 23.38 | element 13 |
| 22 | infinity | 1 | 1.69534 / 36.44 | element 14, diffractive |
| 23 | infinity | 3.79 | air | stop |
| 24 | 28.548 | 3.34 | 1.883 / 40.76 | element 15 |
| 25 | 10.574 | 2.56 | 1.6516 / 58.55 | element 16 |
| 26 | -29.777 | 8.78 | air |  |
| 27 | infinity | 24.47 | 1.58913 / 61.14 | element 17 |
| 28 | -19.983 | 4.51 | air |  |
| 29 | infinity | 5.24 | air | intermediate image |
| 30 | 19.983 | 24.47 | 1.58913 / 61.14 | element 18 |
| 31 | infinity | 8.78 | air |  |
| 32 | 29.777 | 2.56 | 1.6516 / 58.55 | element 19 |
| 33 | -10.574 | 3.34 | 1.883 / 40.76 | element 20 |
| 34 | -28.548 | 4.79 | air |  |
| 35 | infinity | 4.79 | air |  |
| 36 | 28.548 | 3.34 | 1.883 / 40.76 | element 21 |
| 37 | 10.574 | 2.56 | 1.6516 / 58.55 | element 22 |
| 38 | -29.777 | 8.78 | air |  |
| 39 | infinity | 24.47 | 1.58913 / 61.14 | element 23 |
| 40 | -19.983 | 5.24 | air |  |
| 41 | infinity | 5.24 | air | intermediate image |
| 42 | 19.983 | 24.47 | 1.58913 / 61.14 | element 24 |
| 43 | infinity | 8.78 | air |  |
| 44 | 29.777 | 2.56 | 1.6516 / 58.55 | element 25 |
| 45 | -10.574 | 3.34 | 1.883 / 40.76 | element 26 |
| 46 | -28.548 | 4.79 | air |  |
| 47 | infinity | 4.79 | air |  |
| 48 | 28.548 | 3.34 | 1.883 / 40.76 | element 27 |
| 49 | 10.574 | 2.56 | 1.6516 / 58.55 | element 28 |
| 50 | -29.777 | 8.78 | air |  |
| 51 | infinity | 24.47 | 1.58913 / 61.14 | element 29 |
| 52 | -19.983 | 5.24 | air |  |
| 53 | infinity | 21.3 | air | intermediate image |
| 54 | 36.247 | 1.2 | 1.8 / 29.84 | element 30 |
| 55 | 14.7 | 3.82 | 1.58913 / 61.14 | element 31 |
| 56 | -17.353 | 0.84 | air |  |
| 57 | infinity | 1 | 1.69534 / 36.44 | element 32 |
| 58 | infinity | 0 | 1001.0 / -3.45 | element 33 |
| 59 | -1853495.237 | 1 | 1.63387 / 23.38 | element 34 |
| 60 | infinity | 8.33 | air |  |
| 61 | infinity | 3 | 1.76819 / 71.7 | element 35 |
| 62 | infinity | 10.5 | air | to the pupil of the eye, to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 22 | -0.001002624 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fOB | focal length of the objective | surfaces 1 to 14 | 3.07 | mm | 0.01 | printed | Example 11 in text.md |
| z1 | place of the image of the objective behind surface 14 | object 50 in front of surface 1 | 6.68 | mm | 0.05 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints no object distance. The distance of 50 comes from US11079588B2, which prints it
  for the same kind of endoscope.
- The patent describes the diffractive surface as a thin layer of index 1001 with the radius
  498691.247. The optical path here is 1000 times that shape: C2 = -1000 / (2 radius).
- The chief ray at the printed half field of 43.99 degrees makes an image of the height 2.08, less
  than f tan w = 2.96: the strong barrel distortion usual in endoscopes. It leaves the eyepiece at
  4.97 degrees and passes the printed pupil plane, 10.5 behind the last surface, 0.12 from the axis.
- The light leaves the eyepiece as if it came from about 1 m in front of the eye (-1 dioptre), the
  usual setting. The images of the objective and of the relays lie within 0.06 of the planes 15, 29,
  41, 53.
- The patent also prints 23.39 for the focal length of the eyepiece and 3.12 for the whole. The
  eyepiece in the table has 24.25. The light leaves it as expected, so the table is right.
- The patent prints NA 0.12 for the whole endoscope. This is the aperture at the image of the
  objective and in the relays. It gives an entrance pupil of 0.736 mm and a beam of 3.3 mm radius at
  the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
