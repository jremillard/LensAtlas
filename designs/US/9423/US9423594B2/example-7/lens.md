# Miniature camera lens, 6 elements, 2.88 mm

- lens: US9423594B2/example-7
- source: US9423594B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.85
- half_field_deg: 48.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.8157 | 0.33 | 1.53385 / 53.84 | element 1, asphere |
| 2 | -2.4241 | 0.09 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.7203 | 0.99 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -0.9693 | 0.08 | air | asphere |
| 6 | -1.5695 | 0.3 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -27.725 | 0.76 | air | asphere |
| 8 | -0.6472 | 0.41 | 1.53385 / 53.84 | element 4, asphere |
| 9 | -1.0462 | 0.07 | air | asphere |
| 10 | 3.3686 | 0.61 | 1.53385 / 53.84 | element 5, asphere |
| 11 | -13.8096 | 0.07 | air | asphere |
| 12 | 1.4192 | 0.58 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.3209 | 0.4 | air | asphere |
| 14 | infinity | 0.15 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.91950145 | 4.5148805E-03 | 3.0878642E-03 | -3.8539675E-03 | -4.9568548E-03 | -2.6744018E-03 | 1.8384508E-05 | 6.5743136E-02 |
| 2 | -2 | 1.7492954E-03 | -4.0879017E-03 | -3.7458501E-03 | 2.0858978E-03 | -3.8022634E-02 | 2.2907132E-02 | 3.7205184E-01 |
| 4 | -24.17316 | -1.9222202E-02 | 2.3672031E-01 | -5.1351827E-01 | 4.3535406E-01 | -1.1535211E-01 | -4.9764232E-01 | 5.9306138E-01 |
| 5 | -0.32247357 | 1.9390519E-01 | -3.2853837E-02 | 1.1944524E-01 | -2.2853617E-01 | -1.0105417E-01 | 6.6418135E-02 | -1.0450928E-01 |
| 6 | -6.7577507 | 1.6864291E-01 | -1.9500827E-01 | 8.8500924E-02 | -3.2336383E-01 | -1.4111126E-01 | 2.6177395E-01 | -2.4186981E-02 |
| 7 | 3.1143223 | 4.6453957E-02 | -9.7048662E-02 | 4.3030946E-01 | -9.9505504E-01 | 8.6497288E-01 | -2.47033E-01 | -2.8585175E-02 |
| 8 | -1.23746056 | -2.3829392E-01 | 1.1251697E+00 | -3.1311031E+00 | 5.095842E+00 | -4.2062336E+00 | 1.2418307E+00 | 4.5796597E-01 |
| 9 | -1.24027787 | -2.8574129E-01 | 7.9745375E-01 | -1.7678354E+00 | 1.9873616E+00 | -9.7843175E-01 | -6.9747598E-02 | 2.7039512E-01 |
| 10 | -0.16940729 | 5.427026E-02 | -5.2501879E-02 | -1.285229E-02 | -1.1975521E-03 | 6.4641466E-04 | 7.406034E-04 | 1.801052E-04 |
| 11 | -0.0000000199999999895 | 8.0169198E-02 | -1.400894E-02 | -7.1166398E-03 | -3.0805557E-03 | -1.1403931E-03 | -3.7836265E-04 | 3.9011448E-05 |
| 12 | -2.5720318 | 7.217535E-02 | -5.3217742E-01 | 4.728088E-01 | -1.3967309E-01 | -4.1042229E-02 | 4.2402542E-02 | -1.1325079E-02 |
| 13 | -9.5729277 | 1.36977E-01 | -2.5348447E-01 | 1.1921225E-01 | 3.0095989E-02 | -6.0135151E-02 | 2.7567962E-02 | -5.6010657E-03 |

| surface | A10 |
|---|---|
| 1 | -5.0531502E-02 |
| 2 | -3.5536441E-01 |
| 4 | -1.6448073E-01 |
| 5 | 2.634374E-01 |
| 6 | 1.0378299E-01 |
| 7 | 5.5172454E-03 |
| 8 | -2.8903431E-01 |
| 9 | -6.3359407E-02 |
| 10 | -7.8353492E-04 |
| 11 | 2.3738621E-04 |
| 12 | 1.0315642E-03 |
| 13 | 4.230439E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.95 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
