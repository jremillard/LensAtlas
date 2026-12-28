# Miniature camera lens, 5 elements, 5.34 mm, f/2.84

- lens: US9606325B2/embodiment-2
- source: US9606325B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.34
- f_number: 2.84
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.34 mm at f/2.84, with a half field of 23.5 degrees.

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
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.309 | air | stop |
| 2 | 1.548 | 0.782 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.235 | 0.05 | air | asphere |
| 4 | 4.883 | 0.288 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.54 | 0.35 | air | asphere |
| 6 | -17.191 | 0.308 | 1.544 / 55.9 | element 3, asphere |
| 7 | 19.157 | 1.047 | air | asphere |
| 8 | -7.762 | 0.613 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.979 | 0.334 | air | asphere |
| 10 | 4.635 | 0.431 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.079 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.29526 | 9.7831E-03 | 5.7445E-03 | -1.3484E-02 | 1.7604E-02 | -9.2424E-03 | 0 |
| 3 | 18.323 | 8.5819E-02 | -1.5628E-01 | 2.2825E-01 | -1.7077E-01 | 4.4838E-02 | 1.5747E-11 |
| 4 | -46.318 | 3.5994E-02 | -1.5755E-01 | 3.1031E-01 | -2.3522E-01 | 5.1043E-02 | 0 |
| 5 | -2.3537 | 1.3368E-02 | 1.0683E-01 | -1.1949E-01 | 4.7544E-01 | -3.5228E-01 | 0 |
| 6 | 28.553 | 8.4792E-02 | -1.3036E-02 | 2.8226E-02 | 2.0677E-01 | -1.8547E-01 | 0 |
| 7 | -48.53 | 8.8998E-02 | 3.3244E-03 | -1.0081E-02 | 1.2613E-01 | -1.0102E-01 | 0 |
| 8 | 28.542 | 3.4628E-03 | -3.9941E-02 | 1.2994E-02 | 5.2787E-04 | 7.0911E-04 | 0 |
| 9 | -3.092 | 5.8638E-04 | -4.7916E-02 | 2.9263E-02 | -9.7021E-03 | 1.5582E-03 | 0 |
| 10 | -4.8664 | -1.4743E-01 | 2.787E-02 | 1.4952E-02 | -8.3897E-03 | 1.1565E-03 | 0 |
| 11 | -0.48746 | -1.9573E-01 | 7.815E-02 | -2.4302E-02 | 5.3117E-03 | -8.1708E-04 | 6.0177E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.34 | mm | 0.0214 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.64 | mm | 0.0291 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.6 | mm | 0.133 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.02 | mm | 0.0962 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.37 | mm | 0.059 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
