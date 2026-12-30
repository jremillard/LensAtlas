# Zoom lens for a document scanner with two diffractive surfaces, 9 elements, 50.48 to 78.36 mm

- lens: US6542301B1/example-5
- source: US6542301B1
- example: Numerical Example 5, in text.md
- type: image scanner lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 50.48 to 78.36
- magnification: -0.19 to -0.38
- wavelength_um: 0.54607
- reading: AI

## Description

A zoom lens of three groups by Canon for an image scanner. It images a page at 0.19 to 0.38 times
its size on a line sensor, while page and sensor stay in place. Two faces carry fine diffractive
rings against the color error. 9 elements, all surfaces spherical.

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
- Stop: surface 13.
- F-number 6.08 (effective, at the image, at every setting).
- Field: not given in the text.
- Image plane: surface 21, the rear face of the cover glass.

| position | focal length | object distance | magnification | d6 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 50.48 | 273.84 | -0.189 | 22.23 | 22.17 | 35.2 |
| 2 | 78.36 | 256.97 | -0.378 | 0.8 | 18.99 | 76.68 |
| 3 | 64.36 | 270.45 | -0.2659 | 9.05 | 19.75 | 54.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.152 | 1.8 | 1.77621 / 49.6 | element 1 |
| 2 | 27.182 | 10.52 | air |  |
| 3 | -63.238 | 1.8 | 1.48915 / 70.2 | element 2, diffractive |
| 4 | -280.538 | 0.2 | air |  |
| 5 | 40.33 | 2.57 | 1.81265 / 25.4 | element 3 |
| 6 | 62.204 | d6 | air |  |
| 7 | 49.768 | 4.32 | 1.77621 / 49.6 | element 4 |
| 8 | -119.276 | 2.16 | air |  |
| 9 | 30.911 | 6.5 | 1.64268 / 44.9 | element 5 |
| 10 | -173.239 | 0.46 | air |  |
| 11 | -96.897 | 6.5 | 1.85501 / 23.9 | element 6 |
| 12 | 35.185 | 3.77 | air | diffractive |
| 13 | infinity | d13 | air | stop |
| 14 | -14.944 | 1.8 | 1.65223 / 33.8 | element 7 |
| 15 | -18.243 | 0.2 | air |  |
| 16 | 197.384 | 4.28 | 1.67766 / 32.1 | element 8 |
| 17 | -33.142 | 4.16 | air |  |
| 18 | -27.387 | 1.8 | 1.74706 / 27.8 | element 9 |
| 19 | -56.343 | d19 | air |  |
| 20 | infinity | 0.7 | 1.51825 / 64.2 | filter or cover plate |
| 21 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 3.38352E-05 | -8.54788E-08 | 0 |
| 12 | -2.44184E-04 | 3.20842E-07 | -5.99693E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.48 | mm | 0.2019 | printed | lens table of Numerical Example 5 in text.md |
| f_2 | focal length | position 2 | 78.36 | mm | 0.3134 | printed | lens table of Numerical Example 5 in text.md |
| f_3 | focal length | position 3 | 64.36 | mm | 0.2574 | printed | lens table of Numerical Example 5 in text.md |
| g1 | focal length, group 1 (surfaces 1 to 6) |  | -66.01 | mm | 0.132 | printed | Numerical Example 5 |
| g2 | focal length, group 2 (surfaces 7 to 13) |  | 43.75 | mm | 0.088 | printed | Numerical Example 5 |
| g3 | focal length, group 3 (surfaces 14 to 19) |  | 185.06 | mm | 0.37 | printed | Numerical Example 5 |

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
