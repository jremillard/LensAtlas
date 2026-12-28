# Miniature camera lens, 4 elements, 4.1 mm, f/3

- lens: US9753247B2/embodiment-5
- source: US9753247B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 3
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.1 mm at f/3, with a half field of 33.6 degrees.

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
| 1 | 5.869 | 0.444 | 1.544 / 55.9 | element 1, asphere |
| 2 | -3.501 | -0.075 | air | asphere |
| 3 | infinity | 1.204 | air | stop |
| 4 | -0.557 | 0.35 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.072 | 0.07 | air | asphere |
| 6 | 1.265 | 0.65 | 1.544 / 55.9 | element 3, asphere |
| 7 | 82.305 | 0.045 | air | asphere |
| 8 | -14.166 | 0.84 | 1.535 / 55.7 | element 4, asphere |
| 9 | 47.315 | 1.5 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.554 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -9.791 | -9.8805E-02 | -8.6203E-02 | 1.428E-02 | -9.9834E-02 | 0 | 0 |
| 2 | -1.6932 | -1.3655E-01 | -2.3827E-02 | -7.1151E-02 | 4.6064E-02 | 0 | 0 |
| 4 | -2.5036 | -2.2675E-01 | 2.4726E-01 | 1.8792E-01 | -1.8617E-01 | 1.2522E-02 | 6.4333E-04 |
| 5 | -1.8391 | -2.3509E-02 | 6.3181E-02 | 5.7894E-02 | -4.8654E-02 | 3.2286E-02 | -1.295E-02 |
| 6 | -10 | -2.1729E-03 | -5.8126E-03 | 3.1999E-03 | -3.8278E-04 | -8.6113E-07 | 0 |
| 7 | -10 | 1.6564E-02 | 7.3902E-03 | -4.7069E-03 | 1.0101E-03 | -8.4047E-05 | 0 |
| 8 | -1 | 6.0681E-02 | -5.8663E-03 | -1.3567E-03 | 4.6576E-04 | -3.9192E-05 | 0 |
| 9 | -10 | 1.2623E-02 | -4.9859E-03 | 8.0669E-04 | 1.9513E-04 | -3.3644E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.44 | mm | 0.0195 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.28 | mm | 0.162 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
