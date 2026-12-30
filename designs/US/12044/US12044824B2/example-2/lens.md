# Telephoto lens, 4 elements, 11.78 mm, f/3.43

- lens: US12044824B2/example-2
- source: US12044824B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.78
- f_number: 3.43
- half_field_deg: 9.76
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by an unnamed owner from the patent "Optical lens assembly and photographing
module". It has 4 elements and 8 aspheric surfaces. The focal length is 11.78 mm at f/3.43, with a
half field of 9.76 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.43 (focal length divided by entrance pupil diameter).
- Half field: 9.76 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.065 | 1.055 | 1.54 / 56 | element 1, asphere |
| 2 | 22.537 | 0.08 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 15.669 | 2.641 | 1.66 / 20.37 | element 2, asphere |
| 5 | 3.468 | 0.816 | air | asphere |
| 6 | -172.277 | 0.633 | 1.54 / 56 | element 3, asphere |
| 7 | 16.494 | 0.463 | air | asphere |
| 8 | -14.612 | 0.902 | 1.66 / 20.37 | element 4, asphere |
| 9 | -7.991 | 0.1 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 11 | infinity | 4.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.808 | 1.8012E-04 | -1.0489E-04 | 1.7842E-04 | -1.1071E-04 | 4.7293E-06 | 0 | 0 |
| 2 | 0 | -1.637E-02 | 1.0449E-02 | -3.4833E-03 | 3.3847E-04 | 8.9485E-06 | 0 | 0 |
| 4 | 20.916 | -1.0719E-02 | 9.8472E-03 | -3.45E-03 | 4.6384E-04 | 0 | 0 | 0 |
| 5 | -0.33453 | 1.3007E-02 | 1.4907E-02 | -8.4736E-03 | 4.4781E-03 | -2.3155E-04 | 4.6495E-05 | 0 |
| 6 | 0 | -1.4117E-02 | 2.0848E-02 | -1.2386E-02 | 2.2916E-03 | 1.1916E-03 | -4.9373E-05 | -1.0456E-04 |
| 7 | 41.653 | -2.9668E-02 | 2.8194E-02 | -2.2775E-02 | 1.1194E-02 | -3.9727E-03 | 8.5661E-04 | -4.56E-05 |
| 8 | 0 | -2.7771E-02 | 1.1954E-02 | -1.0476E-02 | 5.958E-03 | -1.9972E-03 | -2.3998E-05 | 1.1881E-04 |
| 9 | 12.85 | -1.0593E-02 | 1.2442E-03 | -1.8158E-04 | -1.1865E-04 | 1.0616E-04 | -5.3852E-05 | 1.0507E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.78 | mm | 0.226 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.20, 1.544 for 1.54 / 56
  the focal length is 11.8 mm and the rays meet; with the printed ones it is 11.99 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
