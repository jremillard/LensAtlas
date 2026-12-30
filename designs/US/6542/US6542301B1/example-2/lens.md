# Zoom lens for a document scanner with two diffractive surfaces, 10 elements, 49.35 to 76.32 mm

- lens: US6542301B1/example-2
- source: US6542301B1
- example: Numerical Example 2, in text.md
- type: image scanner lens
- elements: 10
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 49.35 to 76.32
- magnification: -0.19 to -0.38
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens of three groups by Canon for an image scanner. It images a page at 0.19 to 0.38 times
its size on a line sensor, while page and sensor stay in place. Two faces carry fine diffractive
rings against the color error. 10 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.07 nm), as the values of the glasses show, and the Abbe
  number is that of the d line.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C3 r³ + C4 r⁴ + C5 r⁵ + C6 r⁶ + C8 r⁸
  + C10 r¹⁰ in mm at the design wavelength of 0.54607 um, first order. At another wavelength λ the
  path is φ λ / 0.54607 (λ in um). A negative C2 focuses.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number 6.08 (effective, at the image, at every setting).
- Field: not given in the text.
- Image plane: surface 23, the rear face of the cover glass.

| position | focal length | object distance | magnification | d8 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 49.35 | 270.68 | -0.189 | 24.5 | 10.65 | 35.3 |
| 2 | 76.32 | 260.12 | -0.378 | 0.75 | 10.03 | 70.23 |
| 3 | 63.06 | 270.31 | -0.2672 | 9.87 | 10.17 | 50.78 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.856 | 1.8 | 1.77621 / 49.6 | element 1 |
| 2 | 35.86 | 4.75 | air |  |
| 3 | -138.612 | 4 | 1.72056 / 47.9 | element 2 |
| 4 | -44.829 | 5.22 | air |  |
| 5 | -41.149 | 1.8 | 1.76077 / 47.8 | element 3, diffractive |
| 6 | -452.465 | 0.2 | air |  |
| 7 | 58.126 | 3.5 | 1.81265 / 25.4 | element 4 |
| 8 | 145.711 | d8 | air |  |
| 9 | 37.008 | 4.5 | 1.69401 / 54.8 | element 5 |
| 10 | -136.802 | 0.2 | air |  |
| 11 | 36.33 | 7.09 | 1.70042 / 48.5 | element 6 |
| 12 | 49.8 | 3.83 | air | diffractive |
| 13 | infinity | 1.26 | air | stop |
| 14 | -44.966 | 1.7 | 1.79177 / 26.2 | element 7 |
| 15 | 29.367 | 3.24 | air |  |
| 16 | 30.872 | 4.6 | 1.56605 / 60.7 | element 8 |
| 17 | -61.77 | d17 | air |  |
| 18 | 188.04 | 4.5 | 1.81265 / 25.4 | element 9 |
| 19 | -82.844 | 11.16 | air |  |
| 20 | -18.407 | 1.8 | 1.80811 / 46.6 | element 10 |
| 21 | -28.239 | d21 | air |  |
| 22 | infinity | 0.7 | 1.51825 / 64.2 | filter or cover plate |
| 23 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | C2 | C3 | C4 | C5 | C6 | C8 | C10 |
|---|---|---|---|---|---|---|---|
| 5 | 5.60899E-05 | 0 | 1.56486E-08 | 0 | 2.56387E-10 | -2.90023E-12 | 5.06126E-15 |
| 12 | -1.87897E-04 | 3.83107E-06 | -1.42492E-06 | 2.4253E-07 | -1.23936E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.35 | mm | 0.1974 | printed | lens table of Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 76.32 | mm | 0.3053 | printed | lens table of Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 63.06 | mm | 0.2522 | printed | lens table of Numerical Example 2 in text.md |
| g1 | focal length, group 1 (surfaces 1 to 8) |  | -77.15 | mm | 0.154 | printed | Numerical Example 2 |
| g2 | focal length, group 2 (surfaces 9 to 17) |  | 50.06 | mm | 0.1 | printed | Numerical Example 2 |
| g3 | focal length, group 3 (surfaces 18 to 21) |  | 515.88 | mm | 1.032 | printed | Numerical Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients are printed for the d line (587.56 nm), though the patent does not say so: with
  them scaled to the e line by 546.07/587.56 = 0.92941, the printed focal lengths of all groups and
  settings follow to 4 digits, and the image lies on the printed plane within 0.02 mm. Divide by
  0.92941 for the printed values.
- The object distance is the printed distance of 406.98 between object and image less the length of
  the lens. The magnifications follow from it.
- The second list names terms of odd powers too: C3 and C5 belong to r³ and r⁵.
- The table was read by an AI from the text of the patent and traced before it was taken.
