# Zoom lens for a document scanner with two diffractive surfaces, 10 elements, 50.34 to 78 mm

- lens: US6542301B1/example-1
- source: US6542301B1
- example: Numerical Example 1, in text.md
- type: image scanner lens
- elements: 10
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 50.34 to 78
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
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 0.54607 um, first order. At another wavelength λ the path is φ λ / 0.54607 (λ in
  um). A negative C2 focuses.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- F-number 6.08 (effective, at the image, at every setting).
- Field: not given in the text.
- Image plane: surface 23, the rear face of the cover glass.

| position | focal length | object distance | magnification | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 50.34 | 273.98 | -0.189 | 23.05 | 5.28 | 35.2 |
| 2 | 78 | 259.98 | -0.3778 | 0.8 | 3.44 | 73.29 |
| 3 | 64.16 | 272.05 | -0.2659 | 9.4 | 3.98 | 52.08 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.01 | 1.8 | 1.77621 / 49.6 | element 1 |
| 2 | 27.97 | 10.8 | air |  |
| 3 | -51.861 | 1.8 | 1.51825 / 64.2 | element 2, diffractive |
| 4 | -121.884 | 0.2 | air |  |
| 5 | 41.524 | 2.85 | 1.85504 / 23.8 | element 3 |
| 6 | 58.039 | d6 | air |  |
| 7 | 45.902 | 3.87 | 1.77621 / 49.6 | element 4 |
| 8 | -256.077 | 0.2 | air |  |
| 9 | 42.928 | 5.6 | 1.77621 / 49.6 | element 5 |
| 10 | -200.988 | 0.36 | air |  |
| 11 | -133.992 | 6.5 | 1.79192 / 25.7 | element 6 |
| 12 | 56.609 | 5.03 | air | diffractive |
| 13 | infinity | 11.45 | air | stop |
| 14 | -23.56 | 1.8 | 1.72734 / 29.2 | element 7 |
| 15 | 47.507 | 0.26 | air |  |
| 16 | 36.993 | 4.74 | 1.53430 / 48.9 | element 8 |
| 17 | -31.168 | d17 | air |  |
| 18 | 123.573 | 3.35 | 1.76168 / 27.5 | element 9 |
| 19 | -52.131 | 6.36 | air |  |
| 20 | -19.78 | 1.8 | 1.71615 / 53.8 | element 10 |
| 21 | -31.384 | d21 | air |  |
| 22 | infinity | 0.7 | 1.51825 / 64.2 | filter or cover plate |
| 23 | infinity | 0 | air | the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 3.01324E-05 | -9.81085E-08 | 1.25331E-10 |
| 12 | -2.0847E-04 | -2.31693E-08 | -2.47112E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.34 | mm | 0.2014 | printed | lens table of Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 78 | mm | 0.312 | printed | lens table of Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 64.16 | mm | 0.2566 | printed | lens table of Numerical Example 1 in text.md |
| g1 | focal length, group 1 (surfaces 1 to 6) |  | -70.45 | mm | 0.141 | printed | Numerical Example 1 |
| g2 | focal length, group 2 (surfaces 7 to 17) |  | 48.1 | mm | 0.096 | printed | Numerical Example 1 |
| g3 | focal length, group 3 (surfaces 18 to 21) |  | 106.64 | mm | 0.213 | printed | Numerical Example 1 |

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
