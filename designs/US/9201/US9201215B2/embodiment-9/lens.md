# Miniature camera lens, 5 elements, 2.88 mm, f/2.07

- lens: US9201215B2/embodiment-9
- source: US9201215B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.07
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.88 mm at f/2.07, with a
half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop |
| 2 | 1.07 | 0.506 | 1.544 / 55.9 | element 1, asphere |
| 3 | -81.776 | -0.01 | air | asphere |
| 4 | infinity | 0.045 | air |  |
| 5 | -3.763 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 6 | 62.671 | 0.295 | air | asphere |
| 7 | 81.301 | 0.232 | 1.64 / 23.3 | element 3, asphere |
| 8 | 18.692 | 0.244 | air | asphere |
| 9 | -2.153 | 0.291 | 1.64 / 23.3 | element 4, asphere |
| 10 | -2.368 | 0.057 | air | asphere |
| 11 | 1.689 | 0.671 | 1.535 / 56.3 | element 5, asphere |
| 12 | 1.085 | 0.4 | air | asphere |
| 13 | infinity | 0.175 | 1.517 / 64.2 |  |
| 14 | infinity | 0.258 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.018264 | -7.3747E-02 | 3.8517E-01 | -2.1896E+00 | 4.9843E+00 | -6.9761E+00 | 2.1504E+00 | 0 |
| 3 | -90 | -2.4656E-02 | -2.4201E+00 | 1.4487E+01 | -4.4194E+01 | 6.554E+01 | -3.8126E+01 | 0 |
| 5 | -41.729 | 6.7567E-02 | -1.2371E+00 | 1.0745E+01 | -3.57E+01 | 5.7831E+01 | -3.5055E+01 | 0 |
| 6 | 90 | 1.944E-01 | 5.1656E-01 | -1.0906E+00 | 5.2157E+00 | -1.224E+01 | 1.4294E+01 | 0 |
| 7 | 20 | -4.4E-01 | 4.004E-01 | -1.0754E+01 | 7.555E+01 | -2.5021E+02 | 4.0492E+02 | -2.5636E+02 |
| 8 | 0.78833 | 9.2635E-02 | -2.5454E+00 | 5.4738E+00 | -2.0366E+00 | -1.3316E+01 | 2.5139E+01 | -1.3356E+01 |
| 9 | -61.166 | 1.0217E+00 | -2.9936E+00 | 3.3645E+00 | -1.4636E+00 | -1.2915E+00 | 1.6549E+00 | -4.4815E-01 |
| 10 | -16.991 | 9.1806E-01 | -2.2025E+00 | 2.579E+00 | -1.9109E+00 | 8.9425E-01 | -2.349E-01 | 2.5327E-02 |
| 11 | -9.9931 | -4.0099E-01 | 6.2492E-02 | 1.1014E-01 | 4.1023E-03 | -5.5916E-02 | 2.4181E-02 | -3.1982E-03 |
| 12 | -7.578 | -2.0161E-01 | 1.2159E-01 | -8.4882E-02 | 4.3136E-02 | -1.3745E-02 | 2.3006E-03 | -1.4855E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.46 | mm | 0.0437 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.99 | mm | 0.304 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -78.67 | mm | 0.629 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.26 | mm | 0.0741 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
