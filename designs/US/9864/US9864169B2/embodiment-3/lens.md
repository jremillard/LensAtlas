# Wide-angle lens, 4 elements, 3.452 mm, f/2

- lens: US9864169B2/embodiment-3
- source: US9864169B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.452
- f_number: 2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 4 elements and 6 aspheric surfaces. The focal length is 3.452 mm at f/2,
with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.52515845 | 0.3 | 1.62 / 60.32 | element 1 |
| 2 | 4.093262432 | 10.241 | air |  |
| 3 | 6.001165678 | 1.2 | 1.544 / 56.09 | element 2, asphere |
| 4 | -5.957161161 | 0.025 | air | asphere |
| 5 | infinity | 2.641 | air | stop |
| 6 | -5.265819766 | 0.573 | 1.642 / 22.46 | element 3, asphere |
| 7 | 4.275674312 | 0.331 | air | asphere |
| 8 | 4.59616811 | 2.5 | 1.544 / 56.09 | element 4, asphere |
| 9 | -3.423786719 | 2.439 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.13 |  |
| 11 | infinity | 2.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.043291 | -3.169419E-04 | 2.332845E-05 | -1.218823E-05 | 1.112953E-06 |
| 4 | -1.766683 | 2.114466E-03 | -1.104301E-04 | 1.478916E-06 | 5.921332E-07 |
| 6 | 0 | -8.856251E-03 | -3.746985E-05 | 2.586456E-05 | -5.476836E-06 |
| 7 | 0 | -1.98301E-02 | 1.737852E-03 | -1.894962E-04 | 6.879498E-06 |
| 8 | -0.08901162 | -1.053899E-02 | 9.995215E-04 | -7.27787E-05 | 2.981832E-06 |
| 9 | -0.4746839 | 2.461879E-03 | 8.453249E-05 | 2.227315E-05 | 1.160949E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4516 | mm | 0.0138 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.434 | mm | 0.0595 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.678 | mm | 0.0454 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.56 | mm | 0.0285 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.039 | mm | 0.0323 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -3.5912): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
