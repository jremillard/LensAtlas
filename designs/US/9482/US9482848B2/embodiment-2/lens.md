# Miniature camera lens, 5 elements, 3.689 mm, f/1.6

- lens: US9482848B2/embodiment-2
- source: US9482848B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.689
- f_number: 1.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.689 mm at
f/1.6, with a half field of 38 degrees.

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
- Half field: 38.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.422001 | air | stop |
| 2 | 1.59557 | 0.69227 | 1.565 / 58 | element 1, asphere |
| 3 | 4.89445 | 0.491322 | air | asphere |
| 4 | -8.37883 | 0.280336 | 1.65 / 21.4 | element 2, asphere |
| 5 | 7.50723 | 0.115267 | air | asphere |
| 6 | 5.86572 | 0.243155 | 1.65 / 21.4 | element 3, asphere |
| 7 | -10.2322 | 0.486221 | air | asphere |
| 8 | -3.57116 | 0.600001 | 1.55 / 56.5 | element 4, asphere |
| 9 | -1.09535 | 0.413136 | air | asphere |
| 10 | -2.54363 | 0.272301 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.93921 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.255987 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.818324 | 2.66648E-02 | 1.43293E-02 | -1.86114E-03 | 1.97133E-03 | 1.88212E-03 | -3.64895E-04 |
| 3 | -4.616884 | 1.65365E-02 | -2.08481E-02 | 2.46962E-02 | -1.1472E-02 | -1.59091E-03 | 2.10363E-04 |
| 4 | 30.144757 | -8.55049E-02 | 7.065E-03 | 8.91561E-03 | -2.02493E-02 | 1.33056E-02 | -1.35714E-07 |
| 5 | 45.903041 | -1.27717E-01 | 2.4895E-02 | -1.12566E-03 | -2.12761E-02 | 2.22076E-03 | 1.74495E-07 |
| 6 | -24.21018 | -7.18159E-02 | -2.29571E-02 | -1.91164E-02 | 2.14696E-04 | 6.62491E-03 | -1.00644E-02 |
| 7 | 50 | -2.87474E-02 | -2.04934E-02 | -3.6297E-04 | 1.47962E-03 | 1.63463E-03 | 3.79948E-03 |
| 8 | 1.732841 | -2.81598E-02 | 8.73133E-03 | 8.51534E-04 | 1.0503E-03 | 1.79875E-04 | -5.22282E-04 |
| 9 | -3.200884 | -1.52501E-02 | 5.33878E-03 | 1.26464E-03 | -2.40693E-04 | -1.55889E-04 | -8.13786E-06 |
| 10 | -18.201546 | -1.37126E-02 | -5.349E-03 | -1.89897E-04 | 2.50006E-04 | 2.91876E-05 | -6.73092E-06 |
| 11 | -16.991944 | -2.45628E-02 | 1.8224E-03 | -4.11755E-04 | -3.282E-05 | -1.67678E-06 | 2.60464E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68949 | mm | 0.0148 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.88205 | mm | 0.0311 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.99912 | mm | 0.048 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.72256 | mm | 0.0458 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.63622 | mm | 0.0211 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.83495 | mm | 0.0147 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.0001 deg | 2.9335 | mm | 0.0587 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -6.04958): printed focal lengths are at the 555 nm
  reference wavelength, indices are d-line (-5.999 vs -6.050).
- **Doubtful value** `f_element3` (calculated 5.77031): printed focal lengths are at the 555 nm
  reference wavelength, indices are d-line (5.723 vs 5.770).
