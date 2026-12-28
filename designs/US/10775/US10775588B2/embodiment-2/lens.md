# Miniature camera lens, 6 elements, 4.153 mm, f/1.9

- lens: US10775588B2/embodiment-2
- source: US10775588B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.153
- f_number: 1.9
- half_field_deg: 40.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.153 mm at f/1.9, with a half field of
40.22 degrees.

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
- Half field: 40.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.246 | air | stop in the patent, stop |
| 2 | 2.227 | 0.325 | 2.0747 / 41.6 | 1 in the patent, element 1, asphere |
| 3 | 2.947 | 0.183 | air | 2 in the patent, asphere |
| 4 | 7.06 | 0.498 | 2.0054 / 69.98 | 3 in the patent, element 2, asphere |
| 5 | 42.003 | 0.033 | air | 4 in the patent, asphere |
| 6 | 6.919 | 0.215 | 1.6613 / 24.32 | 5 in the patent, element 3, asphere |
| 7 | 2.692 | 0.228 | air | 6 in the patent, asphere |
| 8 | 7.15 | 0.476 | 1.5077 / 70 | 7 in the patent, element 4, asphere |
| 9 | -12.776 | 0.475 | air | 8 in the patent, asphere |
| 10 | -3.87 | 0.535 | 1.5078 / 40 | 9 in the patent, element 5, asphere |
| 11 | -6.362 | 0.248 | air | 10 in the patent, asphere |
| 12 | 1.38 | 0.749 | 1.5067 / 40.04 | 11 in the patent, element 6, asphere |
| 13 | 1.237095 | 0.553 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.549 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15343 | -1.3532506E-02 | 7.974285E-03 | -1.1897358E-02 | 1.4900877E-02 | -9.635057E-03 | 3.99818E-03 | -1.016681E-03 |
| 3 | 3.5532 | -2.1623158E-02 | -4.6633682E-02 | 4.0250863E-02 | 7.340693E-03 | -1.2297593E-02 | 3.780539E-03 | -1.40239E-03 |
| 4 | 7.0662 | 2.1294461E-02 | -3.7674795E-02 | 4.920683E-03 | 4.3649425E-02 | -2.3415992E-02 | -3.44967E-04 | 4.6605E-04 |
| 5 | 986.92 | -6.0283E-03 | 1.4983689E-02 | -1.2748535E-01 | 7.4212806E-02 | 1.4697441E-02 | -1.4703373E-02 | 3.7764E-04 |
| 6 | 16.894 | -1.115662E-01 | 6.111122E-03 | -3.5003884E-02 | -3.0797457E-02 | 8.7143864E-02 | -3.1160135E-02 | 1.65883E-04 |
| 7 | -21.991 | -1.6214011E-02 | 4.7642116E-02 | -1.2065217E-01 | 1.9885068E-01 | -1.2939581E-01 | 3.2511634E-02 | 4.89616E-04 |
| 8 | -146.54 | -3.1741972E-02 | -1.2080745E-02 | 6.517323E-02 | -5.8654869E-02 | -2.18469E-04 | 2.7598452E-02 | -1.1273532E-02 |
| 9 | 57.012 | -5.982857E-03 | -7.7271361E-02 | 1.2659674E-01 | -9.7634544E-02 | 4.1792652E-02 | -7.070618E-03 | -9.66363E-05 |
| 10 | -26.811 | 7.6776544E-02 | -2.9799872E-01 | 3.9830941E-01 | -4.3706733E-01 | 3.053999E-01 | -1.1590206E-01 | 1.8031789E-02 |
| 11 | 10.672 | -1.4847567E-01 | 2.1234583E-01 | -2.6220706E-01 | 1.7465937E-01 | -6.517777E-02 | 1.27E-02 | -9.69E-04 |
| 12 | -8.6677 | -1.4847567E-01 | 2.9136044E-02 | -3.500602E-03 | 2.76021E-05 | 4.4E-05 | 2.64E-06 | -9.55E-07 |
| 13 | -5.3732 | -1.2700307E-01 | 1.6993576E-02 | -2.708539E-03 | 1.80775E-04 | 2.3E-06 | -7.41E-07 | 1.19E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.153 | mm | 0.0166 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.22 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 3.219): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
