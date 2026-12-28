# Miniature camera lens, 6 elements, 2.92 mm, f/2.45

- lens: US8390940B2/embodiment-8
- source: US8390940B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 2.45
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 2.92 mm at f/2.45, with a
half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.23385 | 0.34 | 1.544 / 55.9 | element 1, asphere |
| 3 | 34.8029 | 0.063 | air | asphere |
| 4 | -19.5198 | 0.287 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.9689 | 0.131 | air | asphere |
| 6 | -2.66086 | 0.2 | 1.64 / 23.3 | element 3, asphere |
| 7 | 4.7458 | 0.105 | air | asphere |
| 8 | 3.2845 | 0.242 | 1.64 / 23.3 | element 4, asphere |
| 9 | 4.5257 | 0.181 | air | asphere |
| 10 | -3.7072 | 0.503 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.77492 | 0.166 | air | asphere |
| 12 | -46.2835 | 0.352 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.86058 | 0.483 | air | asphere |
| 14 | infinity | 0.242 | 1.517 / 64.2 |  |
| 15 | infinity | 0.248 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.675853 | 2.64406E-02 | -7.05973E-02 | 7.11239E-02 | -2.85165E-01 | -5.59245E-01 | 0 | 0 |
| 3 | -2855.66 | -1.10132E-02 | -3.66303E-02 | 0 | 0 | 0 | 0 | 0 |
| 4 | -16.5407 | -5.81181E-03 | 3.32637E-02 | 0 | 0 | 0 | 0 | 0 |
| 5 | -0.813513 | -1.70712E-01 | -4.69232E-01 | 5.19047E-01 | -1.24795E+00 | 1.39847E+00 | 0 | 0 |
| 6 | -10.2594 | -2.18872E-01 | -6.69545E-01 | 3.75061E-01 | 6.73119E-01 | 9.09258E-01 | 0 | 0 |
| 7 | 35.2836 | -4.02672E-03 | -1.86248E-01 | 1.56966E-01 | -2.93286E-01 | 3.3943E-01 | 0 | 0 |
| 8 | -88.6008 | -5.12809E-02 | -6.44124E-02 | 1.342E-01 | -8.03097E-02 | -4.60849E-01 | 0 | 0 |
| 9 | -223.461 | -1.35298E-01 | -7.07064E-02 | 3.34339E-02 | 7.93163E-02 | 3.04743E-02 | 0 | 0 |
| 10 | 16.5177 | -4.17692E-02 | -5.55749E-02 | 1.47891E+00 | -5.37126E+00 | 9.05826E+00 | -7.63061E+00 | 2.60899E+00 |
| 11 | -3.51063 | -1.46116E-01 | 1.05681E-01 | 6.57285E-01 | -6.29942E-01 | -1.61059E-01 | 3.62914E-01 | -1.1029E-01 |
| 12 | 1 | -4.70411E-01 | 7.19771E-01 | -6.40101E-01 | 3.83452E-01 | -1.46139E-01 | 3.14937E-02 | -2.92711E-03 |
| 13 | -7.10939 | -2.96714E-01 | 3.44684E-01 | -3.03202E-01 | 1.75722E-01 | -6.42204E-02 | 1.31625E-02 | -1.1369E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.17 | mm | 0.0974 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.64 | mm | 0.0211 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 17.4 | mm | 0.139 | printed | TABLE-US-00022 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00022 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.55 | mm | 0.0124 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
