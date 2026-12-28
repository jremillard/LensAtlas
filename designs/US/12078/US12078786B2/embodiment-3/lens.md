# Miniature camera lens, 6 elements, 3.61 mm, f/2.45

- lens: US12078786B2/embodiment-3
- source: US12078786B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.45
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.61 mm at f/2.45, with a half field of 29 degrees.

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
- Half field: 29.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.184 | air | stop |
| 2 | 1.376 | 0.623 | 1.544 / 55.9 | element 1, asphere |
| 3 | 44.071 | 0.071 | air | asphere |
| 4 | 8.523 | 0.236 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.981 | 0.176 | air | asphere |
| 6 | 2.648 | 0.628 | 1.544 / 55.9 | element 3, asphere |
| 7 | 9.952 | 0.36 | air | asphere |
| 8 | -2.231 | 0.317 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.513 | 0.089 | air | asphere |
| 10 | 2.15 | 0.544 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.061 | 0.195 | air | asphere |
| 12 | -21.896 | 0.42 | 1.544 / 55.9 | element 6, asphere |
| 13 | -4.21 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.133 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.10225 | -2.155E-02 | -4.8157E-02 | -1.6315E-02 | -6.3356E-02 | -6.5097E-02 | 9.7823E-03 |
| 3 | -1 | -1.1218E-01 | -2.7792E-02 | -8.9686E-02 | -1.2621E-01 | 4.8763E-01 | -3.5607E-01 |
| 4 | 77.005 | -1.4011E-01 | 3.2912E-01 | -3.9539E-01 | 1.7716E-01 | 4.4906E-01 | -3.9213E-01 |
| 5 | -9.6828 | -1.0672E-02 | 3.4305E-01 | -1.6648E-01 | 1.591E-02 | 4.0276E-01 | -1.2749E-02 |
| 6 | -1 | -1.899E-01 | 4.3859E-02 | 4.7467E-02 | 4.2225E-02 | -1.5393E-01 | 3.742E-01 |
| 7 | -10.386 | -2.6408E-02 | -2.0901E-01 | 1.7728E-01 | 1.0549E-03 | -1.5329E-01 | 1.575E-01 |
| 8 | -22.629 | 1.1135E-01 | -6.0998E-01 | 5.8383E-01 | -3.6264E-01 | -8.55E-02 | 1.7467E-01 |
| 9 | 1.1927 | 1.1363E-01 | -2.5141E-01 | 1.7687E-01 | -6.252E-02 | -3.4443E-03 | 1.3878E-02 |
| 10 | -20 | -5.2245E-01 | 3.2012E-01 | -1.1746E-01 | 7.0635E-03 | -4.0352E-02 | 3.1165E-02 |
| 11 | -6.4299 | -2.1332E-01 | 1.2211E-01 | -3.441E-02 | -2.5702E-02 | 1.6141E-02 | -2.3361E-03 |
| 12 | -50 | 3.4732E-02 | -3.6358E-03 | -1.4908E-02 | 1.9078E-03 | 1.2529E-03 | -2.3086E-04 |
| 13 | -90 | 2.1403E-02 | -1.2403E-03 | -5.6478E-04 | 7.3108E-05 | -3.4931E-04 | 6.6601E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.09 | mm | 0.0327 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.44 | mm | 0.0515 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -55.18 | mm | 0.441 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.67 | mm | 0.0374 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.5 | mm | 0.076 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
