# Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm, with a diffractive surface

- lens: US10281693B2/example-7
- source: US10281693B2
- example: Example 7 (Table 7) in text.md
- type: relay lens
- elements: 14
- surfaces: sphere, even asphere, diffractive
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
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
| 2 | -48.7189 | 45.6 | air |  |
| 3 | 105 | 7.89 | 1.72916 / 54.6 | element 2 |
| 4 | -122.859 | 2.12 | air |  |
| 5 | 37.155 | 11.09 | 1.64 / 60.2 | element 3 |
| 6 | -55.318 | 2.78 | 1.673 / 38.2 | element 4 |
| 7 | 21.5439 | 23.2 | air |  |
| 8 | infinity | 1.74 | air | stop |
| 9 | -22.7635 | 14.54 | 1.816 / 46.6 | element 5 |
| 10 | -145.329 | 1.3 | air |  |
| 11 | -135 | 0.2 | 1.5571 / 50 | element 6 |
| 12 | -135 | 0.2 | 1.5278 / 33.3 | element 7, diffractive |
| 13 | -135 | 10.07 | 1.72916 / 54.6 | element 8 |
| 14 | -38.0027 | 1 | air |  |
| 15 | 93.4537 | 12.52 | 1.618 / 63.3 | element 9 |
| 16 | -54.8103 | 5 | 1.72047 / 34.7 | element 10 |
| 17 | -80.4643 | 1.5 | air |  |
| 18 | 97.229 | 10 | 1.64 / 60.2 | element 11 |
| 19 | 605.8429 | 1.5 | air |  |
| 20 | 45.2653 | 13.91 | 1.64 / 60.2 | element 12 |
| 21 | -57.0942 | 15.31 | 1.673 / 38.2 | element 13 |
| 22 | 28.6333 | 6 | air |  |
| 23 | -128.463 | 4 | 1.58887 / 61.1 | element 14 |
| 24 | 160.3186 | 45.08 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 24 | 8.1666 | 9.2874E-06 | 7.5646E-09 | 1.1554E-11 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 12 | -0.00019355 | 1.4371e-07 | -4.4294e-11 | 6.1353e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.005 | printed | Example 7 (Table 7) in text.md |
| image | paraxial image from the last surface | object 3 in front of surface 1, diffractive surface at the d line | 45.08 | mm | 0.05 | printed | Example 7 (Table 7) in text.md |
| exp | distance of the exit pupil from the image | ray from the object height 21.6 through the middle of the stop | 80.2 | mm | 0.2 | printed | Example 7 (Table 7) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams traced from object heights 0, 10.8, 16 and 21.6 meet within 0.004, 0.005, 0.006, 0.012 (rms)
  at the image. The image of the edge is at 21.52: -0.4 percent distortion.
- The distance from the exit pupil to the image, for the ray from the edge of the field, is printed
  as 80.20 and calculated as 80.22.
- The patent gives the diffractive surface for the e line (0.5461 um), the glasses for the d line.
  At the d line the diffractive path is 7.6 percent longer; then the image lies at 45.047 (printed
  45.08) and the beams are sharp. The diffractive surface lies between two thin layers of plastic.
- The printed formula has kappa + 1 under the root, so K is the printed kappa.
- The table was read by an AI from the text of the patent and traced before it was taken.
