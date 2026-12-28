# Miniature camera lens, 6 elements, 4.263 mm, f/1.9

- lens: US10795130B2/embodiment-2
- source: US10795130B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.263
- f_number: 1.9
- half_field_deg: 39.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.263 mm at f/1.9, with a half field of
39.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.262 | air | stop in the patent, stop |
| 2 | 2.202 | 0.338 | 2.0993 / 52.2 | 1 in the patent, element 1, asphere |
| 3 | 3.021 | 0.151 | air | 2 in the patent, asphere |
| 4 | 6.988 | 0.436 | 1.6405 / 70 | 3 in the patent, element 2, asphere |
| 5 | 34.413 | 0.04 | air | 4 in the patent, asphere |
| 6 | 6.822 | 0.451 | 2.0995 / 25.96 | 5 in the patent, element 3, asphere |
| 7 | 3.198 | 0.183 | air | 6 in the patent, asphere |
| 8 | 6.886 | 0.423 | 1.5058 / 70 | 7 in the patent, element 4, asphere |
| 9 | -10.424 | 0.382 | air | 8 in the patent, asphere |
| 10 | -4.697 | 0.364 | 1.5309 / 40 | 9 in the patent, element 5, asphere |
| 11 | -7.407 | 0.265 | air | 10 in the patent, asphere |
| 12 | 1.461 | 0.86 | 1.5102 / 40 | 11 in the patent, element 6, asphere |
| 13 | 1.432383 | 0.632 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.628 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.13448 | -1.1767943E-02 | 6.52174E-03 | -1.2664655E-02 | 1.4597614E-02 | -9.707527E-03 | 3.93902E-03 | -1.127184E-03 |
| 3 | 3.3786 | -2.1868146E-02 | -4.7849718E-02 | 3.826495E-02 | 5.905192E-03 | -1.3079166E-02 | 3.449834E-03 | -1.635597E-03 |
| 4 | 8.2553 | 2.1639058E-02 | -3.21509E-02 | 9.932722E-03 | 4.5122295E-02 | -2.426153E-02 | -1.219209E-03 | -1.74873E-05 |
| 5 | 674.22 | -6.398351E-03 | 2.395516E-02 | -1.2192885E-01 | 7.5865978E-02 | 1.4680163E-02 | -1.5185442E-02 | -1.83949E-04 |
| 6 | 25.837 | -8.7314284E-02 | 1.7151E-02 | -3.9750514E-02 | -3.4879448E-02 | 8.5279985E-02 | -3.1483742E-02 | 3.00423E-04 |
| 7 | -19.122 | -6.529701E-03 | 3.9790744E-02 | -1.3836291E-01 | 1.9435653E-01 | -1.2802947E-01 | 3.3920606E-02 | 5.99244E-04 |
| 8 | -58.236 | -2.0088024E-02 | -2.02601E-03 | 6.9304361E-02 | -6.1953133E-02 | -3.670941E-03 | 2.6395449E-02 | -9.918675E-03 |
| 9 | 50.878 | -1.7172625E-02 | -7.3916747E-02 | 1.2851821E-01 | -9.665366E-02 | 4.1938735E-02 | -7.322477E-03 | -2.99988E-04 |
| 10 | -83.651 | 1.0029073E-01 | -2.9217158E-01 | 3.9699914E-01 | -4.3790792E-01 | 3.0492658E-01 | -1.1615682E-01 | 1.7962773E-02 |
| 11 | 7.0843 | -1.1401908E-01 | 2.0941133E-01 | -2.6321925E-01 | 1.7454779E-01 | -6.5165747E-02 | 1.27E-02 | -9.75E-04 |
| 12 | -7.5104 | -1.1401908E-01 | 2.9505315E-02 | -3.46471E-03 | 3.97882E-05 | 4.54E-05 | 2.45E-06 | -1.09E-06 |
| 13 | -4.416 | -1.237629E-01 | 1.8166893E-02 | -2.748508E-03 | 1.77673E-04 | 2.19E-06 | -7.33E-07 | 1.69E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.263 | mm | 0.0171 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.48 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 2.34659): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
