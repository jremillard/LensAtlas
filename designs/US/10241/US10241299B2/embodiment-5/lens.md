# Miniature camera lens, 4 elements, 1.329 mm, f/2.05

- lens: US10241299B2/embodiment-5
- source: US10241299B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.329
- f_number: 2.05
- half_field_deg: 37.51
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.329 mm at
f/2.05, with a half field of 37.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.512 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.067 | air | stop |
| 2 | 0.65717761 | 0.325 | 1.545 / 55.96 | element 1, asphere |
| 3 | 8.979197625 | 0.097 | air | asphere |
| 4 | -1.422865307 | 0.21 | 1.545 / 55.96 | element 2, asphere |
| 5 | -0.616904778 | 0.056 | air | asphere |
| 6 | -0.353893307 | 0.21 | 1.642 / 22.46 | element 3, asphere |
| 7 | -0.41493791 | 0.03 | air | asphere |
| 8 | 0.849089121 | 0.229 | 1.642 / 22.46 | element 4, asphere |
| 9 | 0.408052782 | 0.099 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.03925526 | -1.620391E-01 | -6.42652E+00 | 2.130092E+02 | -4.220815E+03 | 4.457354E+04 | -2.631628E+05 | 6.368479E+05 |
| 3 | 110.6896 | -1.547662E+00 | -1.998224E+00 | -2.696018E+02 | 3.227346E+03 | -2.206555E+04 | 6.78204E+04 | -2.84272E+04 |
| 4 | 8.374418 | -3.589866E+00 | 1.10062E+01 | -7.717802E+02 | 1.170138E+04 | -8.273742E+04 | 3.17433E+05 | -4.659187E+05 |
| 5 | -1.04402 | -1.015161E+00 | -3.531239E+01 | 6.424481E+02 | -5.587356E+03 | 3.109404E+04 | -1.029411E+05 | 1.522332E+05 |
| 6 | -5.014467 | -3.238962E+00 | 2.379891E+01 | -2.795082E+02 | 7.013066E+03 | -8.485975E+04 | 4.432129E+05 | -8.642727E+05 |
| 7 | -0.9846061 | 3.016104E+00 | -1.653534E+01 | 1.39305E+02 | -5.364754E+02 | -2.513836E+02 | 5.043128E+03 | -5.097076E+02 |
| 8 | -9.875459 | -6.640131E+00 | 3.918441E+01 | -1.688453E+02 | -4.449741E+01 | 4.547368E+03 | -2.166284E+04 | 3.399714E+04 |
| 9 | -7.073006 | -2.650595E+00 | 1.129569E+01 | -3.999801E+01 | 9.206871E+01 | -1.330059E+02 | 1.037496E+02 | -3.268016E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.329 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.28 | mm | 0.0102 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.826 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.464 | mm | 0.0837 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.524 | mm | 0.0122 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 10.8595): printed 10.464 is at the 555 nm reference
  wavelength; the table's d-line index gives 10.860.
