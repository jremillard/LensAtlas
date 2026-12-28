# Wide-angle lens, 5 elements, 3.056 mm, f/1.8

- lens: US9625677B2/embodiment-4
- source: US9625677B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.056
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.056 mm at
f/1.8, with a half field of 50 degrees.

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
- Half field: 50.0003 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.27107 | 0.364297 | 1.565 / 54.5 | element 1, asphere |
| 2 | 5.73656 | 0.048781 | air | asphere |
| 3 | infinity | 0.408157 | air | stop |
| 4 | -28.3949 | 0.40763 | 1.565 / 58 | element 2, asphere |
| 5 | -57.1976 | 0.090027 | air | asphere |
| 6 | 4.65897 | 0.299482 | 1.65 / 21.4 | element 3, asphere |
| 7 | 4.23908 | 0.127693 | air | asphere |
| 8 | -7.68506 | 1.726554 | 1.565 / 58 | element 4, asphere |
| 9 | -1.10695 | 0.05 | air | asphere |
| 10 | 1.79945 | 0.614772 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.75326 | 0.9 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.16693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.281548 | 3.02092E-02 | 8.92477E-03 | -4.08576E-02 | 6.02123E-02 | -5.39983E-02 | 9.59441E-03 |
| 2 | -31.904582 | 1.70188E-02 | -1.8077E-02 | -3.24113E-02 | 5.67272E-02 | -8.2874E-02 | 3.06504E-02 |
| 4 | 50 | -2.89436E-02 | -5.15834E-02 | 1.2056E-02 | -5.11372E-02 | 5.4798E-02 | -4.82572E-02 |
| 5 | 50 | -1.17775E-01 | 6.25544E-03 | -2.37285E-02 | -5.18628E-02 | 6.27727E-02 | -3.26909E-02 |
| 6 | -44.254216 | -1.71796E-01 | 7.73545E-03 | -7.1363E-02 | 4.36217E-03 | 2.98921E-02 | -2.32631E-02 |
| 7 | -50 | -5.06515E-02 | -3.4626E-02 | 1.523E-02 | 2.94236E-03 | -3.83877E-03 | 8.4136E-04 |
| 8 | -50 | -1.87607E-02 | 4.39732E-03 | 1.26958E-03 | 1.23135E-04 | -3.42516E-05 | -8.60236E-06 |
| 9 | -1.102161 | 5.51624E-02 | -2.18381E-02 | -1.13105E-04 | 7.8604E-04 | 2.04191E-04 | -4.08117E-05 |
| 10 | -18.876443 | -3.0693E-02 | -3.75069E-03 | 1.4025E-03 | -2.27335E-04 | 4.9491E-05 | -6.3987E-06 |
| 11 | -3.6444 | -3.15543E-02 | 5.79988E-03 | -7.15062E-04 | 4.20025E-05 | -5.30134E-07 | -5.04786E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.0564 | mm | 0.0122 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.3886 | mm | 0.0511 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -99.9999 | mm | 0.8 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.08386 | mm | 0.0167 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.82217 | mm | 0.0226 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
