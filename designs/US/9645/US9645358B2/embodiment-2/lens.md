# Miniature camera lens, 6 elements, 4.566 mm, f/1.6

- lens: US9645358B2/embodiment-2
- source: US9645358B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.566
- f_number: 1.6
- half_field_deg: 40.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co. Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.566 mm at
f/1.6, with a half field of 40.01 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.005 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air |  |
| 2 | infinity | -0.354 | air | stop |
| 3 | 2.432268508 | 0.702 | 1.565 / 58 | element 1, asphere |
| 4 | 15.49285352 | 0.239 | air | asphere |
| 5 | 5.332731181 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 6 | 2.945486977 | 0.583 | air | asphere |
| 7 | 25.02611108 | 0.815 | 1.565 / 58 | element 3, asphere |
| 8 | -3.410753533 | 0.064 | air | asphere |
| 9 | -2.162359973 | 0.23 | 1.584 / 30.2 | element 4, asphere |
| 10 | -4.895337802 | 0.583 | air | asphere |
| 11 | 4.947072805 | 0.843 | 1.571 / 51 | element 5, asphere |
| 12 | -2.732723342 | 0.52 | air | asphere |
| 13 | -2.897974089 | 0.412 | 1.514 / 56.8 | element 6, asphere |
| 14 | 2.672141012 | 0.2 | air | asphere |
| 15 | infinity | 0.2 | 1.517 / 64.13 |  |
| 16 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.03224558 | 3.190979E-03 | 3.133411E-04 | 5.417133E-04 | -8.142544E-05 | 0 | 0 |
| 4 | -49.9968 | -1.231125E-03 | 1.010548E-03 | 6.040756E-04 | -4.15475E-04 | 0 | 0 |
| 5 | -49.99752 | -1.313452E-02 | 4.702609E-03 | 1.212073E-03 | -9.911839E-04 | 0 | 0 |
| 6 | -10.46379 | 3.576069E-03 | 1.131007E-02 | -2.57197E-03 | 8.714632E-04 | 0 | 0 |
| 7 | 31.16978 | -2.787376E-02 | -3.386475E-03 | -3.28879E-03 | 4.290748E-04 | 0 | 0 |
| 8 | 2.824097 | -3.339306E-03 | 3.064057E-03 | -1.787276E-03 | 2.116493E-04 | 0 | 0 |
| 9 | -2.687939 | 8.191322E-03 | 2.276312E-03 | 9.372947E-04 | -3.351114E-04 | 0 | 0 |
| 10 | -0.1758318 | -4.247484E-03 | 1.574645E-03 | 2.284477E-04 | 3.424662E-05 | 0 | 0 |
| 11 | -24.57522 | -5.822425E-03 | -1.627281E-04 | -6.472091E-05 | -1.722002E-05 | -7.681133E-07 | 3.488696E-07 |
| 12 | -7.201144 | -5.135715E-04 | 1.78031E-04 | -8.025645E-05 | -2.999167E-06 | 3.761586E-07 | 1.431293E-07 |
| 13 | -0.156518 | -6.148447E-03 | 1.240888E-04 | 1.790379E-04 | 1.534434E-05 | 2.42847E-07 | -1.398893E-07 |
| 14 | -11.58616 | -1.015907E-02 | 7.947056E-04 | -5.545955E-05 | -1.540871E-06 | 9.675456E-08 | -3.01786E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.566 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.994 | mm | 0.04 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.437 | mm | 0.0835 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.351 | mm | 0.0428 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.816 | mm | 0.0545 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.63 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.005 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -10.5221): patent's f2 corresponds to about 555 nm,
  not the d-line indices (same 0.8-0.9% shift for the flint).
