# Miniature camera lens, 4 elements, 5.98 mm, f/2.75

- lens: US9753254B2/embodiment-7
- source: US9753254B2
- example: Embodiment 7, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.98
- f_number: 2.75
- half_field_deg: 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 5.98 mm at f/2.75, with a half field of 17.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.681 | 0.669 | 1.544 / 55.9 | element 1, asphere |
| 2 | 44.326 | 0.124 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | -2.39 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | -9.554 | 0.825 | air | asphere |
| 6 | -9.923 | 0.435 | 1.583 / 30.2 | element 3, asphere |
| 7 | -3.381 | 1.833 | air | asphere |
| 8 | -3.106 | 0.287 | 1.544 / 55.9 | element 4, asphere |
| 9 | 13.33 | 0.329 | air | asphere |
| 10 | infinity | 0.52 | 1.517 / 64.2 |  |
| 11 | infinity | 0.598 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.0568 | 3.2176E-02 | 3.8264E-03 | -6.936E-04 | 2.5023E-03 | -1.6823E-03 | 0 |
| 2 | 90 | 5.7163E-02 | -1.2024E-02 | -1.9149E-02 | 5.2255E-03 | 2.458E-03 | 0 |
| 4 | -7.6638 | 3.2168E-01 | -3.2787E-01 | 2.6446E-01 | -1.4723E-01 | 4.0998E-02 | 0 |
| 5 | 3.5 | 3.6899E-01 | -2.6372E-01 | 1.9476E-01 | -5.9266E-02 | -3.7892E-03 | 1.2019E-02 |
| 6 | 2.3262 | 1.3095E-02 | -3.3437E-02 | 1.2089E-02 | -3.5038E-03 | 5.096E-03 | -4.4134E-03 |
| 7 | 2.8531 | -2.5111E-03 | -1.3837E-02 | -2.0809E-03 | 2.6804E-03 | 1.6294E-03 | -2.4673E-03 |
| 8 | -4.5432 | -1.8567E-01 | 7.6961E-02 | -2.3167E-02 | -2.7796E-03 | 7.4639E-03 | -2.4913E-03 |
| 9 | 76.497 | -1.3895E-01 | 8.0416E-02 | -2.9361E-02 | 3.6932E-03 | 1.7858E-03 | -6.4015E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.98 | mm | 0.0239 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.97 | mm | 0.0398 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.58 | mm | 0.0686 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
