# Wide-angle lens, 7 elements, 1.6 mm, f/2

- lens: US12674965B2/embodiment-3
- source: US12674965B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6
- f_number: 2
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CALIN TECHNOLOGY CO., LTD. from the patent "Optical imaging lens". It has 7
elements and 10 aspheric surfaces. The focal length is 1.6 mm at f/2, with a half field of 97.5
degrees.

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
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.36 | 1.2 | 1.61 / 60.63 | element 1 |
| 2 | 3.59 | 2.12 | air |  |
| 3 | -42.97 | 0.6 | 1.62 / 60.32 | element 2, asphere |
| 4 | 2 | 1.35 | air | asphere |
| 5 | -70.08 | 1.77 | 1.76 / 27.57 | element 3, asphere |
| 6 | -4.82 | 1.23 | air | asphere |
| 7 | infinity | 0.12 | air | stop |
| 8 | 5.98 | 1 | 1.53 / 66.49 | element 4 |
| 9 | -3.71 | 0.05 | air |  |
| 10 | 731.2 | 1.04 | 1.62 / 60.32 | element 5, asphere |
| 11 | -2.47 | 0.05 | air | asphere |
| 12 | -13.89 | 0.72 | 1.76 / 27.58 | element 6, asphere |
| 13 | 1.89 | 0.24 | air | asphere |
| 14 | 6.68 | 1.86 | 1.55 / 64.88 | element 7, asphere |
| 15 | -2.59 | 0.3 | air | asphere |
| 16 | infinity | 0.4 | 1.52 / 64.17 |  |
| 17 | infinity | 1.29 | air |  |
| 18 | infinity | 0.5 | 1.52 / 64.17 |  |
| 19 | infinity | 0.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -79.5268066 | 8.92641E-03 | -8.8454E-04 | 3.93255E-05 | -2.60883E-07 | 0 | 0 |
| 4 | -3.01613013 | 5.4415827E-02 | -2.61442E-03 | 1.956074E-03 | -1.19888E-05 | 0 | 0 |
| 5 | 59.3943289 | -1.6225401E-02 | 1.156351E-03 | -9.37834E-04 | -5.53173E-05 | 0 | 0 |
| 6 | 1.43961656 | -6.230186E-03 | -1.64085E-04 | -1.09085E-04 | 3.96875E-05 | 0 | 0 |
| 10 | 90 | 4.01344E-04 | -4.22131E-03 | 5.95684E-04 | -3.30523E-04 | 0 | 0 |
| 11 | -0.555243651 | 3.5328748E-02 | -1.7168152E-02 | 1.0320882E-02 | -7.264331E-03 | 2.2552E-03 | -2.4661E-04 |
| 12 | 46.7693001 | -7.3497764E-02 | 1.8808311E-02 | 6.416221E-03 | -9.596024E-03 | 3.3998E-03 | -3.8882E-04 |
| 13 | -3.11249773 | -6.0094842E-02 | 3.260842E-02 | -1.1442781E-02 | 2.453874E-03 | -2.8878E-04 | 1.3965E-05 |
| 14 | -17.6383041 | 3.2006766E-02 | -1.3081178E-02 | 3.844563E-03 | -7.2872E-04 | 8.2452E-05 | -4.155E-06 |
| 15 | -0.708570917 | 1.0228864E-02 | -1.865801E-03 | 1.465608E-03 | -4.46493E-04 | 7.1652E-05 | -4.3994E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.05 | mm | 0.0724 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.05 | mm | 0.0244 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.73 | mm | 0.0538 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.49 | mm | 0.0359 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.97 | mm | 0.0318 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.15 | mm | 0.0172 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element1` (calculated -9.1392): R=11.36/3.59, d=1.2, n=1.61 give -9.14,
  printed -9.05 (index printed to two decimals only).
