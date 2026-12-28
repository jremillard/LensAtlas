# Miniature camera lens, 6 elements, 4.42 mm, f/2.35

- lens: US9235032B1/embodiment-7
- source: US9235032B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: 2.35
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.42 mm at f/2.35, with a half field of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.807 | 0.751 | 1.535 / 55.7 | element 1, asphere |
| 3 | -22.363 | 0.08 | air | asphere |
| 4 | -13.687 | 0.26 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.461 | 0.451 | air | asphere |
| 6 | -89.423 | 0.61 | 1.53 / 55.8 | element 3, asphere |
| 7 | 46.785 | 0.182 | air | asphere |
| 8 | -2.453 | 0.461 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.235 | 0.05 | air | asphere |
| 10 | 8.751 | 0.26 | 1.65 / 21.4 | element 5, asphere |
| 11 | 4.499 | 0.731 | air | asphere |
| 12 | -419.437 | 0.591 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.143 | 0.453 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.174 | 6.4951E-02 | -2.4331E-02 | 1.2748E-02 | -1.4163E-02 | 4.8236E-03 | -6.4703E-03 | 0 |
| 3 | 3 | -4.6606E-02 | 9.6594E-02 | -1.5251E-01 | 5.6618E-02 | 1.3157E-03 | -3.3194E-03 | 0 |
| 4 | 3 | -1.9018E-02 | 2.3359E-01 | -4.9974E-01 | 7.4706E-01 | -8.0258E-01 | 5.015E-01 | -1.2631E-01 |
| 5 | 0.13826 | 7.7704E-03 | 1.4713E-01 | -1.778E-01 | 1.1828E-01 | 2.0547E-02 | -8.2819E-02 | 4.12E-02 |
| 6 | 3 | -1.2211E-01 | 5.8374E-04 | -2.4016E-02 | 2.8379E-02 | -3.8708E-02 | 8.7265E-03 | 0 |
| 7 | 3 | -1.1769E-01 | 3.3961E-03 | -1.6015E-02 | 4.8342E-03 | -1.4248E-05 | -4.4366E-04 | 0 |
| 8 | 1.624 | -2.4667E-02 | 7.2907E-03 | 2.9761E-02 | -6.6339E-03 | -5.1756E-04 | -9.8183E-06 | 0 |
| 9 | -0.67322 | 9.3151E-02 | -8.6316E-02 | 8.7766E-02 | -2.7203E-02 | 2.4342E-03 | -4.5991E-05 | 0 |
| 10 | 3 | -5.1278E-02 | -1.0995E-03 | -7.8975E-03 | 2.0088E-03 | -2.7503E-05 | 4.0035E-05 | 0 |
| 11 | -100 | -3.0657E-02 | -1.1315E-02 | 8.4854E-04 | 3.8353E-04 | 2.0049E-05 | 5.3461E-06 | 0 |
| 12 | 3 | -1.2915E-01 | 6.578E-02 | -3.901E-02 | 1.4349E-02 | -2.7392E-03 | 2.5915E-04 | -1.0696E-05 |
| 13 | -6.8251 | -7.2058E-02 | 4.054E-02 | -1.9183E-02 | 6.0408E-03 | -1.2265E-03 | 1.5339E-04 | -1.0697E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | -1.5026E-07 |
| 13 | 3.1375E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.16 | mm | 0.0253 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.72 | mm | 0.0538 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -57.87 | mm | 0.463 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.11 | mm | 0.0329 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.6 | mm | 0.117 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.98 | mm | 0.0318 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
