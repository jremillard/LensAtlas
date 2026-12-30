# Zoom lens for a document scanner with two diffractive surfaces, 9 elements, 50.51 to 78.32 mm

- lens: US6542301B1/example-4
- source: US6542301B1
- example: Numerical Example 4, in text.md
- type: image scanner lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 50.51 to 78.32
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

| position | focal length | object distance | magnification | d6 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 50.51 | 272.06 | -0.189 | 23.57 | 5.11 | 35.24 |
| 2 | 78.32 | 257.7 | -0.3778 | 0.8 | 0.8 | 76.68 |
| 3 | 64.37 | 270.52 | -0.2658 | 9.29 | 1.64 | 54.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.826 | 1.8 | 1.77621 / 49.6 | element 1 |
| 2 | 27.118 | 11.01 | air |  |
| 3 | -51.803 | 1.8 | 1.48915 / 70.2 | element 2, diffractive |
| 4 | -121.989 | 0.2 | air |  |
| 5 | 39.695 | 2.38 | 1.85501 / 23.9 | element 3 |
| 6 | 55.134 | d6 | air |  |
| 7 | 42.216 | 6.5 | 1.71615 / 53.8 | element 4 |
| 8 | -239.786 | 1.2 | air |  |
| 9 | 40.824 | 6.5 | 1.79013 / 44.2 | element 5 |
| 10 | -125.619 | 0.92 | air |  |
| 11 | -78.064 | 6.5 | 1.85501 / 23.9 | element 6 |
| 12 | 52.64 | 2.99 | air | diffractive |
| 13 | infinity | 19.68 | air | stop |
| 14 | -16.504 | 1.8 | 1.85501 / 23.9 | element 7 |
| 15 | -20.884 | d15 | air |  |
| 16 | 1055.277 | 3.46 | 1.75453 / 35.3 | element 8 |
| 17 | -42.724 | 1.76 | air |  |
| 18 | -24.627 | 1.8 | 1.71615 / 53.8 | element 9 |
| 19 | -35.894 | d19 | air |  |
| 20 | infinity | 0.7 | 1.51825 / 64.2 | filter or cover plate |
| 21 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 1.42488E-05 | -6.49685E-08 | 1.18016E-10 |
| 12 | -2.05743E-04 | 6.58589E-08 | -3.46633E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.51 | mm | 0.202 | printed | lens table of Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 78.32 | mm | 0.3133 | printed | lens table of Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 64.37 | mm | 0.2575 | printed | lens table of Numerical Example 4 in text.md |
| g1 | focal length, group 1 (surfaces 1 to 6) |  | -67.48 | mm | 0.135 | printed | Numerical Example 4 |
| g2 | focal length, group 2 (surfaces 7 to 15) |  | 43.65 | mm | 0.087 | printed | Numerical Example 4 |
| g3 | focal length, group 3 (surfaces 16 to 19) |  | 102.72 | mm | 0.205 | printed | Numerical Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints 50.78 as the shortest focal length, the table 50.51. The table is right: it
  follows from the surfaces.
- The coefficients are printed for the d line (587.56 nm), though the patent does not say so: with
  them scaled to the e line by 546.07/587.56 = 0.92941, the printed focal lengths of all groups and
  settings follow to 4 digits, and the image lies on the printed plane within 0.02 mm. Divide by
  0.92941 for the printed values.
- The object distance is the printed distance of 406.98 between object and image less the length of
  the lens. The magnifications follow from it.
- The table was read by an AI from the text of the patent and traced before it was taken.
