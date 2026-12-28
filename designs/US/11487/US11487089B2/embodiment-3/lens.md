# Miniature camera lens, 5 elements, 3.59 mm, f/2.3

- lens: US11487089B2/embodiment-3
- source: US11487089B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.59
- f_number: 2.3
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly including five lenses of +−++− or +−−+− refractive powers, imaging apparatus and electronic
device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.59 mm at f/2.3, with a
half field of 41.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 2.234 | 0.977 | 1.545 / 56.1 | element 1, asphere |
| 3 | -5.287 | 0.03 | air | asphere |
| 4 | infinity | 0 | air |  |
| 5 | 5.109 | 0.2 | 1.669 / 19.4 | element 2, asphere |
| 6 | 2.308 | 0.313 | air | asphere |
| 7 | 4.566 | 0.259 | 1.614 / 26 | element 3, asphere |
| 8 | 2.705 | 0.031 | air | asphere |
| 9 | infinity | 0.277 | air |  |
| 10 | 4.2 | 0.424 | 1.566 / 37.4 | element 4, asphere |
| 11 | -3.303 | 0.625 | air | asphere |
| 12 | 2.301 | 0.374 | 1.534 / 55.9 | element 5, asphere |
| 13 | 0.934 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.19692 | -6.8476E-02 | 3.128E-01 | -1.6575E+00 | 4.5331E+00 | -7.0591E+00 | 5.8053E+00 | -1.971E+00 |
| 3 | 2.6629 | -1.5187E-01 | -5.8257E-03 | 8.4239E-02 | 6.7335E-01 | -1.5669E+00 | 1.1105E+00 | -2.1792E-01 |
| 5 | -13.99 | -8.3491E-02 | -1.4791E-01 | 3.4869E-01 | 3.4596E-01 | -9.3732E-01 | 4.6142E-01 | 0 |
| 6 | -5.9536 | 5.7799E-03 | 1.4582E-01 | -7.2255E-01 | 1.5504E+00 | -1.4149E+00 | 4.8153E-01 | 0 |
| 7 | -17.305 | -4.5717E-01 | 1.1686E+00 | -3.3686E+00 | 7.5001E+00 | -1.1052E+01 | 9.4349E+00 | -3.9725E+00 |
| 8 | -16.728 | -4.6832E-01 | 1.0264E+00 | -3.1032E+00 | 7.6692E+00 | -1.3711E+01 | 1.6563E+01 | -1.2753E+01 |
| 10 | -50.276 | 2.4841E-02 | -9.8449E-03 | -1.6521E-01 | 2.5755E-01 | -2.8303E-01 | 1.9377E-01 | -9.0249E-02 |
| 11 | -2.3615 | 2.8774E-02 | 1.6748E-01 | -3.6262E-01 | 4.17E-01 | -3.6473E-01 | 2.1425E-01 | -7.403E-02 |
| 12 | -27.505 | -4.0137E-01 | 2.9458E-01 | -1.4991E-01 | 4.2582E-02 | -1.0704E-03 | -2.9176E-03 | 8.287E-04 |
| 13 | -5.1408 | -2.1731E-01 | 1.7307E-01 | -1.0377E-01 | 4.3422E-02 | -1.2642E-02 | 2.5116E-03 | -3.2465E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 6.0176E-01 | 0 |
| 8 | 5.637E+00 | -1.073E+00 |
| 10 | 2.9319E-02 | -4.4908E-03 |
| 11 | 1.3453E-02 | -9.9286E-04 |
| 12 | -9.5759E-05 | 4.1803E-06 |
| 13 | 2.4534E-05 | -8.1674E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.48 | mm | 0.0518 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.42 | mm | 0.0914 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.25 | mm | 0.026 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
