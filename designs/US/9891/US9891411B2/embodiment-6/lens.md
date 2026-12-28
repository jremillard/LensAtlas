# Miniature camera lens, 5 elements, 4.296 mm, f/1.7

- lens: US9891411B2/embodiment-6
- source: US9891411B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.296
- f_number: 1.7
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 5 elements and 9 aspheric surfaces. The focal length is 4.296 mm at
f/1.7, with a half field of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 2.18438354 | 0.783 | 1.545 / 55.96 | element 1, asphere |
| 3 | 9.544730569 | 0 | air | asphere |
| 4 | infinity | 0.231 | air |  |
| 5 | 35.2741465 | 0.35 | 1.642 / 22.46 | element 2, asphere |
| 6 | 4.516340616 | 0.201 | air | asphere |
| 7 | 3.699286938 | 0.519 | 1.545 / 55.96 | element 3, asphere |
| 8 | 5.161182363 | 0.311 | air | asphere |
| 9 | -11.04807582 | 0.701 | 1.545 / 55.96 | element 4 |
| 10 | -1.635488525 | 0.529 | air | asphere |
| 11 | 3.738242049 | 0.502 | 1.545 / 55.96 | element 5, asphere |
| 12 | 1.214119353 | 0.473 | air | asphere |
| 13 | infinity | 0.42 | 1.517 / 64.13 |  |
| 14 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.510085 | 2.36312E-02 | 5.596452E-02 | -1.412067E-01 | 1.800959E-01 | -1.374755E-01 | 5.71601E-02 | -1.065254E-02 |
| 3 | -18.97419 | -6.128259E-02 | 9.457112E-02 | -2.208158E-01 | 2.222909E-01 | -1.281943E-01 | 4.06054E-02 | -5.588977E-03 |
| 5 | -89.99724 | -1.10967E-01 | 1.319269E-01 | -2.704825E-01 | 2.682916E-01 | -1.413346E-01 | 4.1742E-02 | -5.444856E-03 |
| 6 | -23.63059 | -9.460181E-02 | 1.880434E-01 | -2.750442E-01 | 2.373397E-01 | -1.205163E-01 | 3.420934E-02 | -4.464234E-03 |
| 7 | -13.85173 | -7.575492E-02 | 5.020606E-02 | 1.866423E-02 | -9.256396E-02 | 8.780445E-02 | -3.908749E-02 | 6.390642E-03 |
| 8 | -89.99999 | 3.237638E-02 | -1.193555E-01 | 1.360785E-01 | -1.169799E-01 | 6.581486E-02 | -2.277594E-02 | 3.493045E-03 |
| 10 | -4.684638 | -5.558833E-02 | 9.888607E-02 | -9.454952E-02 | 5.527296E-02 | -1.760715E-02 | 2.823402E-03 | -1.800515E-04 |
| 11 | -89.99962 | -6.21316E-02 | 4.891209E-03 | 3.514331E-03 | -9.861279E-04 | 1.117681E-04 | -6.045994E-06 | 1.278164E-07 |
| 12 | -5.415539 | -4.736844E-02 | 1.271774E-02 | -2.539304E-03 | 3.37994E-04 | -2.955112E-05 | 1.536896E-06 | -3.57186E-08 |

| surface | A18 |
|---|---|
| 2 | 5.170214E-05 |
| 3 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2965 | mm | 0.0172 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.997 | mm | 0.04 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.034 | mm | 0.0643 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.242 | mm | 0.17 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.424 | mm | 0.0274 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.54 | mm | 0.0283 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -8.10381): patent's element focal length is at the 555
  nm reference; the printed index 1.642 is the d-line value.
