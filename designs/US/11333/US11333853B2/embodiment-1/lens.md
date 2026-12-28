# Miniature camera lens, 6 elements, 4.307 mm, f/1.75

- lens: US11333853B2/embodiment-1
- source: US11333853B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.307
- f_number: 1.75
- half_field_deg: 42.46
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.307 mm at f/1.75, with a half field
of 42.46 degrees.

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
- Half field: 42.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.475 | air | stop in the patent, stop |
| 2 | 2.086 | 0.731 | 1.5467 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | 4.454 | 0.481 | air | 2 in the patent, asphere |
| 4 | -7.327 | 0.368 | 1.6781 / 19.39 | 3 in the patent, element 2, asphere |
| 5 | -38.733 | 0.09 | air | 4 in the patent, asphere |
| 6 | -23.611 | 0.577 | 1.5467 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -1.501 | 0.224 | air | 6 in the patent, asphere |
| 8 | -1.75 | 0.159 | 1.6516 / 22.54 | 7 in the patent, element 4, asphere |
| 9 | -7.577 | 0.488 | air | 8 in the patent, asphere |
| 10 | 2.456 | 0.67 | 1.6464 / 23.54 | 9 in the patent, element 5, asphere |
| 11 | 10.059 | 0.964 | air | 10 in the patent, asphere |
| 12 | -6.507 | 0.252 | 1.5467 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | 2.451 | 0.338 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.15 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.53599 | 3.0931E-02 | -1.8473E-02 | -2.3863E-02 | 7.1658E-02 | -6.3792E-02 | 2.8909E-02 | -7.6416E-03 |
| 3 | 8.946 | -2.9874E-02 | 9.3589E-02 | -1.9439E-01 | 3.3679E-01 | -3.8594E-01 | 2.6678E-01 | -1.1153E-01 |
| 4 | 33.296 | -9.0745E-02 | 1.0996E-01 | -3.3749E-01 | 7.4795E-01 | -1.0956E+00 | 9.9135E-01 | -5.2423E-01 |
| 5 | -1000 | -3.3509E-02 | 4.775E-03 | -2.5167E-01 | 7.7288E-01 | -1.2198E+00 | 1.1489E+00 | -6.4036E-01 |
| 6 | -71.338 | -3.6905E-02 | 1.4877E-02 | 2.8038E-01 | -9.8115E-01 | 1.7773E+00 | -1.9797E+00 | 1.3336E+00 |
| 7 | -8.2763 | -1.2496E-01 | 1.8977E-01 | -5.2835E-02 | -3.269E-01 | 7.0552E-01 | -7.1001E-01 | 3.9214E-01 |
| 8 | -11.386 | -8.3459E-02 | 1.8489E-01 | -2.0958E-01 | 1.7753E-01 | -1.1879E-01 | 6.3197E-02 | -2.3895E-02 |
| 9 | -26.438 | -7.7851E-02 | 3.8206E-02 | 2.0164E-02 | -4.6674E-02 | 3.414E-02 | -1.2324E-02 | 2.3115E-03 |
| 10 | -20.243 | 4.5648E-02 | -8.8532E-02 | 8.6995E-02 | -6.167E-02 | 2.826E-02 | -8.1865E-03 | 1.4282E-03 |
| 11 | -84.948 | 3.8593E-02 | -5.3401E-02 | 4.1114E-02 | -2.2919E-02 | 8.4304E-03 | -1.9869E-03 | 2.8869E-04 |
| 12 | 1.196 | -1.0416E-01 | 3.186E-02 | -6.6921E-03 | 2.0699E-03 | -5.5666E-04 | 8.9573E-05 | -8.1354E-06 |
| 13 | -15.475 | -7.326E-02 | 2.8272E-02 | -9.3123E-03 | 2.3298E-03 | -4.0713E-04 | 4.6803E-05 | -3.3363E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.0554E-03 | -3.7294E-04 |
| 3 | 2.8346E-02 | -2.3099E-03 |
| 4 | 1.5269E-01 | -1.9064E-02 |
| 5 | 1.8883E-01 | -2.0788E-02 |
| 6 | -4.9859E-01 | 7.9391E-02 |
| 7 | -1.1547E-01 | 1.4211E-02 |
| 8 | 5.3594E-03 | -5.2073E-04 |
| 9 | -1.8482E-04 | -1.837E-06 |
| 10 | -1.3537E-04 | 5.1457E-06 |
| 11 | -2.359E-05 | 8.3035E-07 |
| 12 | 3.9137E-07 | -7.8678E-09 |
| 13 | 1.3279E-07 | -2.2323E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.307 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.46 deg | 4 | mm | 0.08 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
