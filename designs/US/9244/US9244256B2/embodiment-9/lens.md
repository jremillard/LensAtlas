# Miniature camera lens, 5 elements, 3.64 mm, f/2.23

- lens: US9244256B2/embodiment-9
- source: US9244256B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.23
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.64 mm at f/2.23, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.043 | air | stop |
| 2 | 4.517 | 0.398 | 1.542 / 62.9 | element 1, asphere |
| 3 | infinity | 0.05 | air | asphere |
| 4 | 1.906 | 0.28 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.777 | 0.313 | air | asphere |
| 6 | infinity | 0.529 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.335 | 0.517 | air | asphere |
| 8 | -0.54 | 0.397 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.04 | 0.03 | air | asphere |
| 10 | infinity | 0.022 | air |  |
| 11 | 1.537 | 1.092 | 1.535 / 55.7 | element 5, asphere |
| 12 | -100 | 1 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.856 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 3.8049 | -1.8755E-02 | 3.4819E-02 | -3.9486E-01 | 9.5118E-01 | -1.3777E+00 | 1.0455E+00 | -3.4628E-01 |
| 3 | -1 | -8.9505E-02 | 6.5767E-02 | -2.5002E-01 | 2.1751E-01 | -1.7127E-01 | 1.5965E-01 | -7.2472E-02 |
| 4 | -24.888 | 2.5547E-01 | -8.5093E-01 | 2.0224E+00 | -3.6307E+00 | 3.9348E+00 | -2.3149E+00 | 5.5838E-01 |
| 5 | -3.6448 | -8.6338E-02 | 6.0525E-02 | -4.9E-02 | -1.971E-01 | 3.3178E-01 | -2.5756E-01 | 8.3268E-02 |
| 6 | -1 | -1.4898E-01 | 1.2475E-01 | -5.8628E-01 | 1.1931E+00 | -1.4055E+00 | 9.0323E-01 | -2.2306E-01 |
| 7 | -3.7022 | -1.7671E-01 | 1.2162E-01 | -2.8731E-01 | 3.3174E-01 | -1.0808E-01 | -4.643E-02 | 3.0851E-02 |
| 8 | -1.4479 | 1.4944E-01 | -6.2256E-01 | 1.2257E+00 | -1.2185E+00 | 7.5354E-01 | -3.0304E-01 | 5.6955E-02 |
| 9 | -1.0527 | 1.3273E-01 | -2.5646E-01 | 3.414E-01 | -2.0799E-01 | 6.1578E-02 | -7.0544E-03 | -2.8211E-05 |
| 11 | -1.3936 | -1.4954E-01 | 8.9353E-02 | -4.2885E-02 | 1.3198E-02 | -2.3578E-03 | 2.2171E-04 | -8.4599E-06 |
| 12 | -90 | 6.7126E-02 | -5.9172E-02 | 2.6795E-02 | -8.1405E-03 | 1.5662E-03 | -1.6697E-04 | 7.3796E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.33 | mm | 0.0666 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -280.12 | mm | 2.24 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.29 | mm | 0.0343 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.52 | mm | 0.0202 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
