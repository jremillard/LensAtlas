# Zoom lens for a document scanner with a diffractive surface, 7 elements, 50.12 to 77.72 mm

- lens: US6542301B1/example-7
- source: US6542301B1
- example: Numerical Example 7, in text.md
- type: image scanner lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 50.12 to 77.72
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
| 1 | 50.12 | 277.92 | -0.189 | 22.89 | 17.88 | 37.45 |
| 2 | 77.72 | 263.45 | -0.3778 | 0.8 | 13.36 | 78.53 |
| 3 | 63.9 | 275.7 | -0.2659 | 9.34 | 14.8 | 56.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -247.347 | 1.8 | 1.77621 / 49.6 | element 1 |
| 2 | 35.239 | 7.98 | air | asphere |
| 3 | 43.797 | 3.06 | 1.76859 / 26.5 | element 2 |
| 4 | 89.771 | d4 | air |  |
| 5 | 43.653 | 5.18 | 1.69401 / 54.8 | element 3 |
| 6 | -101.96 | 0.2 | air |  |
| 7 | 42.919 | 6.5 | 1.77621 / 49.6 | element 4 |
| 8 | 1487.782 | 1.65 | air |  |
| 9 | -83.709 | 6.5 | 1.85501 / 23.9 | element 5 |
| 10 | 56.834 | 6.16 | air | diffractive |
| 11 | infinity | d11 | air | stop |
| 12 | 764.531 | 6.5 | 1.80811 / 46.6 | element 6 |
| 13 | -62.231 | 2.81 | air |  |
| 14 | -19.955 | 1.8 | 1.57088 / 63.2 | element 7 |
| 15 | -32.791 | d15 | air |  |
| 16 | infinity | 0.7 | 1.51825 / 64.2 | filter or cover plate |
| 17 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.16886E-07 | -8.67561E-10 | -7.17236E-13 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 10 | -1.72471E-04 | 2.15567E-07 | -8.39713E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.12 | mm | 0.2005 | printed | lens table of Numerical Example 7 in text.md |
| f_2 | focal length | position 2 | 77.72 | mm | 0.3109 | printed | lens table of Numerical Example 7 in text.md |
| f_3 | focal length | position 3 | 63.9 | mm | 0.2556 | printed | lens table of Numerical Example 7 in text.md |
| g1 | focal length, group 1 (surfaces 1 to 4) |  | -69.079 | mm | 0.138 | printed | Numerical Example 7 |
| g2 | focal length, group 2 (surfaces 5 to 11) |  | 44.794 | mm | 0.09 | printed | Numerical Example 7 |
| g3 | focal length, group 3 (surfaces 12 to 15) |  | 282.1 | mm | 0.564 | printed | Numerical Example 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients are printed for the d line (587.56 nm), though the patent does not say so: with
  them scaled to the e line by 546.07/587.56 = 0.92941, the printed focal lengths of all groups and
  settings follow to 4 digits, and the image lies on the printed plane within 0.02 mm. Divide by
  0.92941 for the printed values.
- The object distance is the printed distance of 406.98 between object and image less the length of
  the lens. The magnifications follow from it.
- The patent marks surface 13 with a star, but gives the aspheric terms to surface 2, which is
  right: only there the picture is sharp. At the longest setting the light is less sharp (0.046 mm
  rms) than in example 10, which has a second asphere on surface 14. A set of terms may be missing
  in the print.
- The table was read by an AI from the text of the patent and traced before it was taken.
