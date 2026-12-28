# Miniature camera lens, 5 elements, 6.78 mm, f/3

- lens: US9581789B2/embodiment-2
- source: US9581789B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.78
- f_number: 3
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.78 mm at f/3, with a half field of 15.1 degrees.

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
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.51 | 1.241 | 1.544 / 55.9 | element 1, asphere |
| 2 | -5.633 | -0.033 | air | asphere |
| 3 | infinity | 0.162 | air | stop |
| 4 | -4.452 | 0.3 | 1.65 / 21.5 | element 2, asphere |
| 5 | 3.25 | 0.355 | air | asphere |
| 6 | 536.247 | 0.453 | 1.65 / 21.5 | element 3, asphere |
| 7 | -5.89 | 0.052 | air | asphere |
| 8 | -3.844 | 0.525 | 1.544 / 55.9 | element 4, asphere |
| 9 | 9.608 | 0.827 | air | asphere |
| 10 | -2.54 | 1.117 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.782 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.472 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.2845 | 2.5092E-01 | -2.3675E-01 | 2.5124E-01 | -1.9415E-01 | 9.4743E-02 | -2.0697E-02 |
| 2 | -90 | -7.7036E-02 | 1.3754E-01 | -5.5272E-02 | -4.6495E-02 | 2.5199E-02 | -2.4449E-04 |
| 4 | -31.962 | -3.364E-02 | 1.5643E-01 | 6.169E-01 | -2.5667E+00 | 3.3597E+00 | -1.5803E+00 |
| 5 | 1.373 | 1.3005E-01 | 8.3933E-02 | 1.5222E+00 | -5.0496E+00 | 7.9896E+00 | -5.0837E+00 |
| 6 | 90 | -7.8775E-02 | 3.3494E-01 | -4.3181E-01 | 8.6293E-01 | -6.908E-01 | 0 |
| 7 | 15.718 | -3.8909E-01 | 1.5133E+00 | -3.6035E+00 | 4.7696E+00 | -2.4518E+00 | 0 |
| 8 | -1.8102 | -1.5562E-01 | 1.1642E+00 | -2.7019E+00 | 1.8117E+00 | 1.6668E+00 | -1.9525E+00 |
| 9 | 86.624 | 2.5786E-01 | 1.7743E-01 | -9.4477E-01 | 1.195E+00 | -6.7604E-01 | 1.3497E-01 |
| 10 | -7.2613 | 1.0686E-02 | 7.2757E-02 | -4.856E-02 | 1.0149E-02 | 2.662E-04 | -1.199E-04 |
| 11 | -50.467 | -5.4627E-02 | 8.3536E-03 | 1.3892E-02 | -8.9891E-03 | 1.959E-03 | -1.5119E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.78 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.84 | mm | 0.0227 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.96 | mm | 0.0717 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.98 | mm | 0.0398 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.08 | mm | 0.0966 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
