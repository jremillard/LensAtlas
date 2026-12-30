# Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm, with a diffractive surface

- lens: US10281693B2/example-6
- source: US10281693B2
- example: Example 6 (Table 6) in text.md
- type: relay lens
- elements: 15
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
| 2 | -49.4429 | 49.13 | air |  |
| 3 | 85 | 8.86 | 1.72916 / 54.6 | element 2 |
| 4 | -101.6868 | 4.9 | air |  |
| 5 | 33.6683 | 10.23 | 1.5186 / 69.9 | element 3 |
| 6 | -47.2902 | 5.08 | 1.673 / 38.2 | element 4 |
| 7 | 18.6598 | 16.73 | air |  |
| 8 | infinity | 1.43 | air | stop |
| 9 | -23.6781 | 3.26 | 1.673 / 38.2 | element 5 |
| 10 | 33.878 | 6.28 | 1.8081 / 22.8 | element 6 |
| 11 | -139.267 | 5.57 | 1.64 / 60.2 | element 7 |
| 12 | -45.849 | 1.3 | air |  |
| 13 | -60.9765 | 0.2 | 1.5571 / 50 | element 8 |
| 14 | -60.9765 | 0.2 | 1.5278 / 33.3 | element 9, diffractive |
| 15 | -60.9765 | 2.5 | 1.72047 / 34.7 | element 10 |
| 16 | 39.8827 | 12.82 | 1.603 / 65.4 | element 11 |
| 17 | -40.9681 | 1.05 | air |  |
| 18 | 63.6951 | 15.05 | 1.72916 / 54.6 | element 12 |
| 19 | -44.0406 | 2.5 | 1.738 / 32.3 | element 13 |
| 20 | -116.4938 | 11.67 | air |  |
| 21 | 53.9969 | 13 | 1.72916 / 54.6 | element 14 |
| 22 | 198.5828 | 11.74 | air |  |
| 23 | -142.3128 | 7.59 | 1.58887 / 61.1 | element 15, asphere |
| 24 | 29.7521 | 45.86 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 23 | 9.0628 | -6.7441E-06 | 7.0992E-10 | -1.7502E-12 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 14 | -0.00018243 | 8.9235e-08 | -1.8511e-10 | 9.2372e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.005 | printed | Example 6 (Table 6) in text.md |
| image | paraxial image from the last surface | object 3 in front of surface 1, diffractive surface at the d line | 45.86 | mm | 0.05 | printed | Example 6 (Table 6) in text.md |
| exp | distance of the exit pupil from the image | ray from the object height 21.6 through the middle of the stop | 80.95 | mm | 0.2 | printed | Example 6 (Table 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams traced from object heights 0, 10.8, 16 and 21.6 meet within 0.007, 0.008, 0.012, 0.019 (rms)
  at the image. The image of the edge is at 21.62: +0.1 percent distortion.
- The distance from the exit pupil to the image, for the ray from the edge of the field, is printed
  as 80.95 and calculated as 80.96.
- The patent gives the diffractive surface for the e line (0.5461 um), the glasses for the d line.
  At the d line the diffractive path is 7.6 percent longer; then the image lies at 45.867 (printed
  45.86) and the beams are sharp. The diffractive surface lies between two thin layers of plastic.
- The printed formula has kappa + 1 under the root, so K is the printed kappa.
- The table was read by an AI from the text of the patent and traced before it was taken.
