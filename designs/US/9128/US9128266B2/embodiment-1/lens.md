# Miniature camera lens, 5 elements, 2.99 mm, f/2.5

- lens: US9128266B2/embodiment-1
- source: US9128266B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.99
- f_number: 2.5
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.99 mm at f/2.5, with a half field of 43.1 degrees.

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
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.002 | air | stop |
| 2 | 2.363 | 0.337 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.39 | 0.094 | air | asphere |
| 4 | 2.523 | 0.365 | 1.544 / 55.9 | element 2, asphere |
| 5 | -102.237 | 0.284 | air | asphere |
| 6 | -7.028 | 0.244 | 1.633 / 23.4 | element 3, asphere |
| 7 | 5.75 | 0.262 | air | asphere |
| 8 | -2.066 | 0.653 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.485 | 0.05 | air | asphere |
| 10 | 0.976 | 0.616 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.919 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.3115 | -2.5353E-02 | -3.4096E-02 | -4.488E-01 | 1.322E+00 | -2.505E+00 | 1.5344E+00 | -5.5299E-01 |
| 3 | -10.924 | -1.4437E-01 | -3.5922E-01 | -3.28E-02 | 2.4829E-02 | 5.3078E-02 | -2.9896E-01 | -1.045E-01 |
| 4 | -5.2642 | -4.7904E-02 | -2.9384E-01 | 7.1115E-04 | -7.5404E-01 | 7.5678E-01 | -3.4389E-01 | 2.142E-01 |
| 5 | -20 | -8.0616E-02 | -1.4579E-01 | 9.1553E-03 | -5.3985E-01 | 5.9919E-13 | -1.0545E-01 | 6.2591E-02 |
| 6 | 28.813 | -3.8672E-01 | -2.0271E-01 | 4.5186E-01 | -6.4168E-01 | 1.2212E+00 | -6.8467E-01 | 4.3463E-02 |
| 7 | -20 | -2.4157E-01 | 2.373E-01 | -5.2093E-01 | 7.1706E-01 | -4.545E-01 | 1.1178E-01 | 5.1733E-03 |
| 8 | -19.65 | 1.2454E-01 | -1.615E-01 | 2.3771E-01 | -3.7372E-01 | 3.4901E-01 | -1.7392E-01 | 3.5376E-02 |
| 9 | -0.035674 | -1.3662E-01 | 3.16E-01 | -3.1413E-01 | 2.8102E-01 | -1.4907E-01 | 4.049E-02 | -4.1717E-03 |
| 10 | -4.0207 | -5.6617E-02 | -2.1733E-02 | 2.0623E-02 | -5.5628E-03 | 6.6392E-04 | -2.7418E-05 | -4.1103E-07 |
| 11 | -0.98799 | -2.9795E-01 | 1.2615E-01 | -4.3155E-02 | 1.0303E-02 | -1.5462E-03 | 1.2986E-04 | -4.6469E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.99 | mm | 0.012 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.85 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.53 | mm | 0.0362 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.96 | mm | 0.0397 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.96 | mm | 0.0557 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.63 | mm | 0.085 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
