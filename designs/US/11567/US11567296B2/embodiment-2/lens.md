# Miniature camera lens, 4 elements, 2.808 mm, f/2.04

- lens: US11567296B2/embodiment-2
- source: US11567296B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.808
- f_number: 2.04
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 4 elements and 8 aspheric surfaces. The focal length is 2.808 mm at f/2.04, with a half field of
38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop in the patent, stop |
| 2 | 1.528 | 0.759 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -13.487 | 0.267 | air | 2 in the patent, asphere |
| 4 | -1.969 | 0.373 | 1.6359 / 23.82 | 3 in the patent, element 2, asphere |
| 5 | -12.614 | 0.246 | air | 4 in the patent, asphere |
| 6 | 6.448 | 0.657 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -0.813 | 0.076 | air | 6 in the patent, asphere |
| 8 | 3.024 | 0.315 | 1.5438 / 56.03 | 7 in the patent, element 4, asphere |
| 9 | 0.563 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.367 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.4508 | 1.117E-01 | 7.1354E-01 | -7.6533E+00 | 3.5458E+01 | -8.9505E+01 | 1.1602E+02 | -6.0915E+01 |
| 3 | -389.83 | -2.5161E-01 | -1.0676E-01 | 4.0786E-02 | -9.0888E-01 | 2.4631E+00 | -1.6716E-01 | -3.0983E+00 |
| 4 | -12.922 | -6.8273E-01 | 7.0158E-01 | -2.5226E+00 | 1.0592E+01 | -2.1453E+01 | 2.5675E+01 | -1.5112E+01 |
| 5 | -13.701 | -1.875E-01 | -8.3992E-01 | 5.4376E+00 | -1.4614E+01 | 2.2458E+01 | -1.7874E+01 | 5.7001E+00 |
| 6 | -180.63 | 1.8975E-01 | -6.3765E-01 | 1.1639E+00 | -1.205E+00 | 7.0137E-01 | -2.0992E-01 | 2.1982E-02 |
| 7 | -1.1361 | 8.5652E-01 | -1.6825E+00 | 2.2251E+00 | -1.6522E+00 | 6.9144E-01 | -1.5692E-01 | 1.5261E-02 |
| 8 | -200.74 | -3.2423E-01 | -8.3737E-02 | 4.4959E-01 | -3.5549E-01 | 1.3231E-01 | -2.4639E-02 | 1.8588E-03 |
| 9 | -4.9106 | -3.0067E-01 | 2.9931E-01 | -2.1557E-01 | 1.0291E-01 | -3.04E-02 | 4.8959E-03 | -3.2404E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.808 | mm | 0.0112 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 2.297 | mm | 0.0459 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
