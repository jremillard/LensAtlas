# Zoom lens for a document scanner with a diffractive surface, 7 elements, 50.34 to 77.87 mm

- lens: US6542301B1/example-10
- source: US6542301B1
- example: Numerical Example 10, in text.md
- type: image scanner lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 50.34 to 77.87
- magnification: -0.19 to -0.38
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens of three groups by Canon for an image scanner. It images a page at 0.19 to 0.38 times
its size on a line sensor, while page and sensor stay in place. One face near the stop carries fine
diffractive rings against the color error. 7 elements, 2 aspheric surfaces.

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
| 1 | 50.34 | 280.57 | -0.189 | 22.89 | 18.36 | 35.2 |
| 2 | 77.87 | 266.66 | -0.3779 | 0.8 | 14.09 | 75.47 |
| 3 | 64.1 | 278.59 | -0.2659 | 9.36 | 15.51 | 53.56 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -241.212 | 1.8 | 1.79013 / 44.2 | element 1 |
| 2 | 36.369 | 7.65 | air |  |
| 3 | 47.805 | 3 | 1.85501 / 23.9 | element 2 |
| 4 | 97.937 | d4 | air | asphere |
| 5 | 42.185 | 5.44 | 1.64512 / 58.4 | element 3 |
| 6 | -89.698 | 1.5 | air |  |
| 7 | 36.603 | 6.5 | 1.80401 / 42.2 | element 4 |
| 8 | 729.165 | 0.99 | air |  |
| 9 | -94.262 | 6.5 | 1.85501 / 23.9 | element 5 |
| 10 | 40.909 | 5.3 | air | diffractive |
| 11 | infinity | d11 | air | stop |
| 12 | 189.833 | 4.93 | 1.70557 / 41.2 | element 6 |
| 13 | -82.817 | 3.85 | air |  |
| 14 | -18.23 | 1.8 | 1.60548 / 60.7 | element 7, asphere |
| 15 | -25.517 | d15 | air |  |
| 16 | infinity | 0.7 | 1.51825 / 64.2 | filter or cover plate |
| 17 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -4.45035E-07 | -3.9852E-10 | -2.78287E-13 |
| 14 | 0 | 1.21955E-07 | 5.5223E-09 | 4.34741E-12 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 10 | -1.95539E-04 | -9.33685E-08 | -1.59134E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.34 | mm | 0.2014 | printed | lens table of Numerical Example 10 in text.md |
| f_2 | focal length | position 2 | 77.87 | mm | 0.3115 | printed | lens table of Numerical Example 10 in text.md |
| f_3 | focal length | position 3 | 64.1 | mm | 0.2564 | printed | lens table of Numerical Example 10 in text.md |
| g1 | focal length, group 1 (surfaces 1 to 4) |  | -70.5 | mm | 0.141 | printed | Numerical Example 10 |
| g2 | focal length, group 2 (surfaces 5 to 11) |  | 44.397 | mm | 0.089 | printed | Numerical Example 10 |
| g3 | focal length, group 3 (surfaces 12 to 15) |  | 269.1 | mm | 0.538 | printed | Numerical Example 10 |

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
