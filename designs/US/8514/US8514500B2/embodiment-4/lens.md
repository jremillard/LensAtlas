# Miniature camera lens, 5 elements, 4.28 mm, f/2.7

- lens: US8514500B2/embodiment-4
- source: US8514500B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 2.7
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.28 mm at f/2.7, with a half field of 33.6
degrees.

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
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.49057 | 0.571 | 1.544 / 55.9 | element 1, asphere |
| 2 | -20.4749 | -0.04 | air | asphere |
| 3 | infinity | 0.067 | air | stop |
| 4 | -36.3636 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 5.7318 | 0.806 | air | asphere |
| 6 | -0.69813 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 7 | -0.9426 | 0.05 | air | asphere |
| 8 | 1.56153 | 0.515 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.51937 | 0.225 | air | asphere |
| 10 | 18.3193 | 1.173 | 1.535 / 56.3 | element 5, asphere |
| 11 | -16.3399 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.14628 | 8.74161E-03 | -4.41489E-02 | -2.56715E-02 | -1.6274E-01 | 1.06815E-01 | -1.66917E-01 | 1.37499E-01 |
| 2 | 2 | -1.58894E-01 | 2.85836E-02 | 4.13849E-02 | -7.20484E-02 | -3.66919E-02 | -2.05971E-02 | 9.68582E-02 |
| 4 | 2 | 1.0772E-02 | 1.13794E-01 | 6.73538E-02 | -9.21614E-03 | 7.96501E-02 | -1.89329E-02 | -2.18201E-02 |
| 5 | -17.0848 | 1.41569E-01 | 4.2215E-02 | 4.64074E-02 | -1.13712E-02 | -1.23555E-02 | 2.66116E-01 | -9.75143E-02 |
| 6 | -3.75679 | -4.69421E-01 | 3.89737E-01 | 1.18511E-01 | -1.11534E-01 | -3.56704E-01 | 7.31592E-01 | -5.05161E-01 |
| 7 | -1.39911 | -4.16308E-02 | 2.46055E-02 | 1.1576E-01 | 7.4532E-02 | -4.51605E-02 | -5.2121E-02 | 2.37105E-02 |
| 8 | -16.8907 | -1.19029E-01 | 2.21455E-02 | -6.52836E-03 | -7.34246E-05 | -1.54276E-04 | 3.71103E-04 | 0 |
| 9 | -6.04694 | -7.59055E-02 | 2.37867E-02 | -7.29591E-03 | 1.0423E-03 | 3.12225E-05 | -2.92266E-05 | 0 |
| 10 | -1 | -1.39717E-02 | 4.08687E-03 | -1.82157E-04 | -7.50202E-05 | -1.79268E-06 | 0 | 0 |
| 11 | -1 | -2.71239E-02 | 3.73318E-04 | 7.28919E-04 | -1.94383E-05 | -1.09546E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.72 | mm | 0.0618 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7 | mm | 0.056 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 31.3 | mm | 0.25 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.35 | mm | 0.131 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
