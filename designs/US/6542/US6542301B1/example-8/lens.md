# Zoom lens for a document scanner with a diffractive surface, 7 elements, 50.88 to 78.2 mm

- lens: US6542301B1/example-8
- source: US6542301B1
- example: Numerical Example 8, in text.md
- type: image scanner lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 50.88 to 78.2
- magnification: -0.19 to -0.38
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens of three groups by Canon for an image scanner. It images a page at 0.19 to 0.38 times
its size on a line sensor, while page and sensor stay in place. One face near the stop carries fine
diffractive rings against the color error. 7 elements, 1 aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.07 nm), as the values of the glasses show, and the Abbe
  number is that of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.54607 um, first order. At another wavelength λ the path is φ λ / 0.54607 (λ in
  um). A negative C2 focuses.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- F-number 6.08 (effective, at the image, at every setting).
- Field: not given in the text.
- Image plane: surface 17, the rear face of the cover glass.

| position | focal length | object distance | magnification | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 50.88 | 286.5 | -0.189 | 20.71 | 17.67 | 35.2 |
| 2 | 78.2 | 270.68 | -0.378 | 0.8 | 13.34 | 75.26 |
| 3 | 64.53 | 283.3 | -0.2659 | 8.54 | 14.8 | 53.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -190.109 | 1.8 | 1.80811 / 46.6 | element 1 |
| 2 | 36.987 | 6.13 | air |  |
| 3 | 42.152 | 3.17 | 1.81265 / 25.4 | element 2 |
| 4 | 86.438 | d4 | air |  |
| 5 | 41.459 | 5.76 | 1.69401 / 54.8 | element 3 |
| 6 | -83.85 | 0.52 | air |  |
| 7 | 36.608 | 6.5 | 1.72056 / 47.9 | element 4 |
| 8 | 622.363 | 1.24 | air |  |
| 9 | -76.515 | 6.5 | 1.85501 / 23.9 | element 5, diffractive |
| 10 | 47.754 | 6.36 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 497.421 | 2.32 | 1.80401 / 42.2 | element 6 |
| 13 | -68.803 | 4.1 | air |  |
| 14 | -17.647 | 1.8 | 1.48915 / 70.2 | element 7, asphere |
| 15 | -27.949 | d15 | air |  |
| 16 | infinity | 0.7 | 1.51825 / 64.2 | filter or cover plate |
| 17 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 1.27585E-07 | 1.19181E-08 | 4.00623E-12 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 9 | -1.33872E-04 | -1.36902E-07 | -2.47204E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.88 | mm | 0.2035 | printed | lens table of Numerical Example 8 in text.md |
| f_2 | focal length | position 2 | 78.2 | mm | 0.3128 | printed | lens table of Numerical Example 8 in text.md |
| f_3 | focal length | position 3 | 64.53 | mm | 0.2581 | printed | lens table of Numerical Example 8 in text.md |
| g1 | focal length, group 1 (surfaces 1 to 4) |  | -67.803 | mm | 0.136 | printed | Numerical Example 8 |
| g2 | focal length, group 2 (surfaces 5 to 11) |  | 42.597 | mm | 0.085 | printed | Numerical Example 8 |
| g3 | focal length, group 3 (surfaces 12 to 15) |  | 255.66 | mm | 0.511 | printed | Numerical Example 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients are printed for the d line (587.56 nm), though the patent does not say so: with
  them scaled to the e line by 546.07/587.56 = 0.92941, the printed focal lengths of all groups and
  settings follow to 4 digits, and the image lies on the printed plane within 0.02 mm. Divide by
  0.92941 for the printed values.
- The object distance is the printed distance of 406.98 between object and image less the length of
  the lens. The magnifications follow from it.
- The patent marks surfaces 10 and 13 with stars, but the lists give the phase terms to surface 9
  and the aspheric terms to surface 14. The lists are right: the printed focal lengths and a sharp
  picture follow only with them.
- The table was read by an AI from the text of the patent and traced before it was taken.
