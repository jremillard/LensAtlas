# Miniature camera lens, 6 elements, 6.7 mm, f/2.84

- lens: US8335043B2/table-19
- source: US8335043B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- f_number: 2.84
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image taking optical system". It
has 6 elements and 10 aspheric surfaces. The focal length is 6.7 mm at f/2.84, with a half field of
38.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.838587 | 0.7 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.663434 | 0.806 | air | asphere |
| 3 | -16.65239 | 1.012 | 1.633 / 23.4 | element 2, asphere |
| 4 | -15.192421 | 0.14 | air | asphere |
| 5 | -12.111144 | 0.706 | 1.544 / 55.9 | element 3, asphere |
| 6 | -11.921201 | 0.105 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 4.712874 | 1.767 | 1.729 / 54.5 | element 4 |
| 9 | -3.453824 | 0.365 | air |  |
| 10 | -5.177268 | 0.6 | 1.65 / 21.4 | element 5, asphere |
| 11 | 18.986818 | 1.104 | air | asphere |
| 12 | -50.410052 | 0.595 | 1.583 / 30.2 | element 6, asphere |
| 13 | 2.331169 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 0.55 | 1.517 / 64.2 |  |
| 17 | infinity | 0.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.35373 | -2.75432E-02 | 2.85272E-03 | 2.74233E-04 | -5.41092E-05 | 0 |
| 2 | -6.63535 | -8.88114E-04 | 1.72694E-03 | 9.87214E-04 | 1.33266E-05 | 0 |
| 3 | -10.2082 | -7.30265E-03 | 2.73054E-03 | -1.7574E-03 | 3.50318E-04 | 0 |
| 4 | -58.8742 | 6.10943E-03 | 5.80227E-04 | 5.72425E-04 | 9.95481E-05 | 0 |
| 5 | 46.4939 | 3.19333E-02 | 8.35676E-03 | 2.75171E-04 | 1.31674E-04 | 0 |
| 6 | -16.1518 | 1.30427E-02 | 8.34472E-03 | -2.88163E-03 | 1.25303E-03 | 0 |
| 10 | 2.51689 | -1.25649E-02 | -4.40755E-03 | 1.14362E-03 | -1.07967E-04 | 0 |
| 11 | 66.7075 | -1.00667E-02 | 8.92414E-04 | -3.69909E-04 | 1.53785E-05 | 0 |
| 12 | -3.33166 | -8.5369E-02 | 1.36916E-02 | 2.86562E-04 | -4.06935E-05 | -7.42327E-06 |
| 13 | -100 | -6.36699E-02 | 2.05543E-03 | 4.05868E-04 | 4.95095E-05 | 5.46303E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 205.85 | mm | 1.65 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 215.85 | mm | 1.73 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 604.57 | mm | 4.84 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
