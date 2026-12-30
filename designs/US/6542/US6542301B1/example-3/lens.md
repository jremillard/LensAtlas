# Zoom lens for a document scanner with two diffractive surfaces, 11 elements, 49.93 to 76.91 mm

- lens: US6542301B1/example-3
- source: US6542301B1
- example: Numerical Example 3, in text.md
- type: image scanner lens
- elements: 11
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 49.93 to 76.91
- magnification: -0.19 to -0.38
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens of three groups by Canon for an image scanner. It images a page at 0.19 to 0.38 times
its size on a line sensor, while page and sensor stay in place. Two faces carry fine diffractive
rings against the color error. 11 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.07 nm), as the values of the glasses show, and the Abbe
  number is that of the d line.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.54607 um, first order. At another wavelength λ the path is φ λ / 0.54607 (λ in
  um). A negative C2 focuses.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- F-number 6.08 (effective, at the image, at every setting).
- Field: not given in the text.
- Image plane: surface 25, the rear face of the cover glass.

| position | focal length | object distance | magnification | d8 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 49.93 | 276.17 | -0.189 | 19.95 | 9.96 | 35.17 |
| 2 | 76.91 | 259.88 | -0.3779 | 0.58 | 8.63 | 72.16 |
| 3 | 63.59 | 272.52 | -0.2671 | 8.04 | 9 | 51.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.527 | 1.8 | 1.80401 / 42.2 | element 1 |
| 2 | 30.944 | 4.99 | air |  |
| 3 | -93.441 | 3.06 | 1.64129 / 55.4 | element 2 |
| 4 | -40.489 | 4.22 | air |  |
| 5 | -36.649 | 1.8 | 1.72341 / 50.3 | element 3, diffractive |
| 6 | -8467.623 | 0.2 | air |  |
| 7 | 61.644 | 2.83 | 1.85504 / 23.8 | element 4 |
| 8 | 298.165 | d8 | air |  |
| 9 | 50.087 | 3.84 | 1.77621 / 49.6 | element 5 |
| 10 | -189.493 | 0.2 | air |  |
| 11 | 41.058 | 6.19 | 1.77621 / 49.6 | element 6 |
| 12 | -664.409 | 0.21 | air |  |
| 13 | -556.861 | 4.8 | 1.74706 / 27.8 | element 7 |
| 14 | 71.243 | 5.43 | air | diffractive |
| 15 | infinity | 0.98 | air | stop |
| 16 | -44.237 | 1.8 | 1.74706 / 27.8 | element 8 |
| 17 | 30.381 | 2.35 | air |  |
| 18 | 30.211 | 3.91 | 1.48915 / 70.2 | element 9 |
| 19 | -54.449 | d19 | air |  |
| 20 | 141.89 | 2.7 | 1.76859 / 26.5 | element 10 |
| 21 | -76.043 | 11.92 | air |  |
| 22 | -18.736 | 1.8 | 1.77621 / 49.6 | element 11 |
| 23 | -27.087 | d23 | air |  |
| 24 | infinity | 0.7 | 1.51825 / 64.2 | filter or cover plate |
| 25 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | 4.30916E-05 | 2.73761E-08 | -3.36964E-10 |
| 14 | -1.92394E-04 | -2.35725E-09 | -1.33623E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.93 | mm | 0.1997 | printed | lens table of Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 76.91 | mm | 0.3076 | printed | lens table of Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 63.59 | mm | 0.2544 | printed | lens table of Numerical Example 3 in text.md |
| g1 | focal length, group 1 (surfaces 1 to 8) |  | -66.46 | mm | 0.133 | printed | Numerical Example 3 |
| g2 | focal length, group 2 (surfaces 9 to 19) |  | 48.25 | mm | 0.097 | printed | Numerical Example 3 |
| g3 | focal length, group 3 (surfaces 20 to 23) |  | 177.08 | mm | 0.354 | printed | Numerical Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients are printed for the d line (587.56 nm), though the patent does not say so: with
  them scaled to the e line by 546.07/587.56 = 0.92941, the printed focal lengths of all groups and
  settings follow to 4 digits, and the image lies on the printed plane within 0.02 mm. Divide by
  0.92941 for the printed values.
- The object distance is the printed distance of 406.98 between object and image less the length of
  the lens. The magnifications follow from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
