# Camera lens, 5 elements, 4.58 mm, f/2.8

- lens: US10359607B2/embodiment-8
- source: US10359607B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.58
- f_number: 2.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly, imaging
apparatus and electronic device". It has 5 elements and 6 aspheric surfaces. The focal length is
4.58 mm at f/2.8, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.237 | 0.6 | 1.804 / 46.5 | element 1 |
| 2 | 3 | 1.268 | air |  |
| 3 | 4.609 | 2.256 | 1.806 / 40.9 | element 2 |
| 4 | -19.054 | 0.076 | air |  |
| 5 | infinity | 0.292 | air | stop |
| 6 | 14.561 | 0.43 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.659 | 0.087 | air | asphere |
| 8 | 3.662 | 1.956 | 1.544 / 56 | element 4, asphere |
| 9 | -2.286 | 1.4 | air | asphere |
| 10 | 5.246 | 0.643 | 1.544 / 56 | element 5, asphere |
| 11 | 1.623 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.462 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 45.741 | -8.5953E-02 | 1.5251E-01 | -3.3294E-01 | 4.2778E-01 | -3.0832E-01 | 9.5268E-02 | 0 |
| 7 | -5.6043 | -1.0238E-01 | 1.7927E-01 | -2.1364E-01 | 1.5226E-01 | -6.1433E-02 | 1.0536E-02 | 0 |
| 8 | -37.269 | 9.5201E-03 | 3.1717E-02 | -2.9169E-02 | 1.4321E-02 | -4.0588E-03 | 5.6725E-04 | -2.8248E-05 |
| 9 | -1.4935 | -1.497E-02 | 1.4631E-02 | -1.8036E-02 | 1.5214E-02 | -6.9992E-03 | 1.7339E-03 | -1.712E-04 |
| 10 | -89.38 | -7.6399E-02 | 6.8066E-03 | 1.217E-03 | 6.9073E-05 | -2.3745E-04 | 5.3795E-05 | -3.5458E-06 |
| 11 | -5.7809 | -3.5193E-02 | 6.4399E-03 | -7.3951E-04 | 3.5207E-05 | 3.588E-07 | -1.1873E-07 | 5.5059E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.58 | mm | 0.0183 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.92 | mm | 0.0794 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.81 | mm | 0.0385 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.61 | mm | 0.0369 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
