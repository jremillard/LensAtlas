# Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm, with a diffractive surface

- lens: US10281693B2/example-5
- source: US10281693B2
- example: Example 5 (Table 5) in text.md
- type: relay lens
- elements: 15
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.125
- wavelength_um: 0.5876
- reading: AI

## Description

Relay lens that images the picture made by one lens once more, upright and in the same size, onto
the sensor of a camera (24 x 36 mm). By NIKON CORPORATION, from the patent "Inverted
equal-magnification relay lens and camera system". It lets a camera use lenses that were made for
another camera or adds room for filters. The ray bundles are as inclined on the sensor as they were
in the first picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.5461 um, first order. At another wavelength λ the path is φ λ / 0.5461 (λ
  in um). A negative C2 focuses.

## System

- Object at a distance of 3 from surface 1.
- Stop: surface 8.
- Numerical aperture at the object 0.125.
- Field: object heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | 1.816 / 46.6 | element 1 |
| 2 | -49.5705 | 90.5 | air |  |
| 3 | 76.5179 | 8 | 1.72916 / 54.6 | element 2 |
| 4 | -149.4628 | 2.9 | air |  |
| 5 | 30.7273 | 10.4 | 1.5186 / 69.9 | element 3 |
| 6 | -71.4176 | 2.5 | 1.673 / 38.2 | element 4 |
| 7 | 21.5031 | 11.8 | air |  |
| 8 | infinity | 5 | air | stop |
| 9 | -29.6372 | 2.5 | 1.673 / 38.2 | element 5 |
| 10 | 94.0758 | 9.5 | 1.8081 / 22.8 | element 6 |
| 11 | -120 | 4.15 | 1.64 / 60.2 | element 7 |
| 12 | -67.7824 | 1 | air |  |
| 13 | -95.188 | 0.2 | 1.5571 / 50 | element 8 |
| 14 | -95.188 | 0.2 | 1.5278 / 33.3 | element 9, diffractive |
| 15 | -95.188 | 10.35 | 1.72047 / 34.7 | element 10 |
| 16 | 59.8752 | 12.25 | 1.72916 / 54.6 | element 11 |
| 17 | -57.1593 | 1.05 | air |  |
| 18 | 82.8091 | 13.1 | 1.72916 / 54.6 | element 12 |
| 19 | -55.607 | 5.45 | 1.673 / 38.2 | element 13 |
| 20 | -163.7125 | 23.1 | air |  |
| 21 | 71.4453 | 13 | 1.72916 / 54.6 | element 14 |
| 22 | -610.1088 | 6.85 | air |  |
| 23 | -47.3477 | 3.05 | 1.56384 / 60.7 | element 15 |
| 24 | 31.8966 | 45.05 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 14 | -0.00021062 | 1.785e-07 | -1.9799e-10 | 5.1578e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.005 | printed | Example 5 (Table 5) in text.md |
| image | paraxial image from the last surface | object 3 in front of surface 1, diffractive surface at the d line | 45.05 | mm | 0.05 | printed | Example 5 (Table 5) in text.md |
| exp | distance of the exit pupil from the image | ray from the object height 21.6 through the middle of the stop | 82.69 | mm | 0.2 | printed | Example 5 (Table 5) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams traced from object heights 0, 10.8, 16 and 21.6 meet within 0.003, 0.005, 0.009, 0.029 (rms)
  at the image. The image of the edge is at 21.26: -1.6 percent distortion.
- The distance from the exit pupil to the image, for the ray from the edge of the field, is printed
  as 82.69 and calculated as 82.73.
- The patent gives the diffractive surface for the e line (0.5461 um), the glasses for the d line.
  At the d line the diffractive path is 7.6 percent longer; then the image lies at 45.048 (printed
  45.05) and the beams are sharp. The diffractive surface lies between two thin layers of plastic.
- The table was read by an AI from the text of the patent and traced before it was taken.
