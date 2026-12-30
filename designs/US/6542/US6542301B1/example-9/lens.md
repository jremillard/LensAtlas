# Zoom lens for a document scanner with a diffractive surface, 8 elements, 49.84 to 77.47 mm

- lens: US6542301B1/example-9
- source: US6542301B1
- example: Numerical Example 9, in text.md
- type: image scanner lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 49.84 to 77.47
- magnification: -0.19 to -0.38
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens of three groups by Canon for an image scanner. It images a page at 0.19 to 0.38 times
its size on a line sensor, while page and sensor stay in place. One face near the stop carries fine
diffractive rings against the color error. 8 elements, 1 aspheric surface.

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
- Image plane: surface 19, the rear face of the cover glass.

| position | focal length | object distance | magnification | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 49.84 | 273.57 | -0.189 | 24.06 | 3.45 | 35.38 |
| 2 | 77.47 | 260.23 | -0.3779 | 0.8 | 0.2 | 75.23 |
| 3 | 63.65 | 272.16 | -0.2658 | 9.7 | 1.13 | 53.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -339.318 | 1.8 | 1.77621 / 49.6 | element 1 |
| 2 | 38.608 | 10.56 | air |  |
| 3 | 45.687 | 3 | 1.85501 / 23.9 | element 2 |
| 4 | 70.234 | d4 | air |  |
| 5 | 42.43 | 5.2 | 1.64512 / 58.4 | element 3 |
| 6 | -381.547 | 2.7 | air |  |
| 7 | 42.322 | 6.5 | 1.69979 / 55.5 | element 4 |
| 8 | -103.95 | 2.21 | air |  |
| 9 | -60.646 | 6.5 | 1.85501 / 23.9 | element 5 |
| 10 | 129.619 | 3.17 | air | diffractive |
| 11 | infinity | 18.92 | air | stop |
| 12 | -26.204 | 1.8 | 1.58879 / 30.8 | element 6, asphere |
| 13 | -41.619 | d13 | air |  |
| 14 | -940.339 | 2.88 | 1.83932 / 37.2 | element 7 |
| 15 | -43.926 | 2.78 | air |  |
| 16 | -18.867 | 1.8 | 1.60548 / 60.7 | element 8 |
| 17 | -29.893 | d17 | air |  |
| 18 | infinity | 0.7 | 1.51825 / 64.2 | filter or cover plate |
| 19 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 1.05105E-06 | 1.22116E-08 | 6.47327E-11 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 10 | -1.38315E-04 | -8.88535E-08 | -1.71281E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.84 | mm | 0.1994 | printed | lens table of Numerical Example 9 in text.md |
| f_2 | focal length | position 2 | 77.47 | mm | 0.3099 | printed | lens table of Numerical Example 9 in text.md |
| f_3 | focal length | position 3 | 63.65 | mm | 0.2546 | printed | lens table of Numerical Example 9 in text.md |
| g1 | focal length, group 1 (surfaces 1 to 4) |  | -69.839 | mm | 0.14 | printed | Numerical Example 9 |
| g2 | focal length, group 2 (surfaces 5 to 13) |  | 44.99 | mm | 0.09 | printed | Numerical Example 9 |
| g3 | focal length, group 3 (surfaces 14 to 17) |  | 137.59 | mm | 0.275 | printed | Numerical Example 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients are printed for the d line (587.56 nm), though the patent does not say so: with
  them scaled to the e line by 546.07/587.56 = 0.92941, the printed focal lengths of all groups and
  settings follow to 4 digits, and the image lies on the printed plane within 0.02 mm. Divide by
  0.92941 for the printed values.
- The object distance is the printed distance of 406.98 between object and image less the length of
  the lens. The magnifications follow from it.
- The stars of the patent mark a wrong surface for the asphere; the list of coefficients is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
