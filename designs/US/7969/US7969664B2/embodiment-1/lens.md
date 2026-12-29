# Miniature camera lens, 4 elements, 3.68 mm, f/2.8

- lens: US7969664B2/embodiment-1
- source: US7969664B2
- example: Embodiment 1, page 8 of the PDF
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.8
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.68 mm at f/2.8, with a half field of
31.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.015 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.73925 | 0.625 | 1.544 / 55.9 | element 1, asphere |
| 2 | -5.0905 | 0.154 | air | asphere |
| 3 | -11.9259 | 0.415 | 1.632 / 23.4 | element 2, asphere |
| 4 | 2.80352 | 0.511 | air | asphere |
| 5 | -1.92584 | 0.851 | 1.544 / 55.9 | element 3, asphere |
| 6 | -0.91133 | 0.05 | air | asphere |
| 7 | 2.48611 | 0.464 | 1.53 / 55.8 | element 4, asphere |
| 8 | 0.94687 | 0.533 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.825 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.338884 | -2.01351E-03 | -6.32634E-02 | 1.07177E-01 | -1.69248E-01 | 0 | 0 | 0 |
| 2 | 13.4421 | 5.25614E-02 | -1.23161E-01 | -1.41528E-01 | 1.76598E-01 | 0 | 0 | 0 |
| 3 | -1 | 1.25177E-01 | -2.35722E-01 | -1.33563E-02 | 1.46175E-01 | 0 | 0 | 0 |
| 4 | 0.800042 | 1.44634E-01 | -1.26894E-01 | 8.2107E-02 | 0 | 0 | 0 | 0 |
| 5 | -1.30573 | 2.84179E-02 | -2.56766E-01 | -6.2617E-02 | 5.09976E-01 | 1.42992E-01 | -1.43405E+00 | 1.00769E+00 |
| 6 | -1.02146 | 1.30316E-01 | -3.22351E-01 | 2.62094E-01 | -1.25891E-01 | -2.40606E-03 | 5.11965E-02 | -2.94147E-02 |
| 7 | -1 | -3.1933E-01 | 9.84235E-02 | -1.12246E-02 | 1.50679E-02 | -7.38414E-03 | -3.29043E-03 | 1.53198E-03 |
| 8 | -5.0378 | -1.86511E-01 | 8.77564E-02 | -3.38882E-02 | 6.71457E-03 | 3.67034E-04 | -5.18231E-04 | 7.14831E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.825 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 8 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US07969664-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An aspheric term differs between the Zemax file and the patent: surface 5, power 14: -1.43405
  here, 1.63605 there (size only). The printed one is used.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.84494). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
