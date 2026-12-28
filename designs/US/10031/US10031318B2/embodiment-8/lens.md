# Miniature camera lens, 6 elements, 4.88 mm, f/2.25

- lens: US10031318B2/embodiment-8
- source: US10031318B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.88
- f_number: 2.25
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.88 mm at f/2.25, with a half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.335 | air | stop |
| 2 | 1.819 | 0.8 | 1.545 / 56.1 | element 1, asphere |
| 3 | -118.322 | 0.05 | air | asphere |
| 4 | -10.773 | 0.25 | 1.66 / 20.4 | element 2, asphere |
| 5 | 12.03 | 0.333 | air | asphere |
| 6 | -10.842 | 0.482 | 1.578 / 36 | element 3, asphere |
| 7 | -22.33 | 0.119 | air | asphere |
| 8 | 26.462 | 0.34 | 1.66 / 20.4 | element 4, asphere |
| 9 | 17.487 | 0.566 | air | asphere |
| 10 | 4.26 | 0.747 | 1.545 / 56.1 | element 5, asphere |
| 11 | 36.394 | 0.437 | air | asphere |
| 12 | 3.613 | 0.408 | 1.515 / 56.5 | element 6, asphere |
| 13 | 1.407 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.358 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.65182 | -1.4511E-02 | -8.1773E-03 | -7.9346E-03 | 3.958E-03 | -2.7864E-03 | -2.3252E-03 | 0 |
| 3 | -90 | -3.6107E-02 | 4.4454E-02 | -2.2331E-02 | -2.8832E-02 | 3.062E-02 | -1.0832E-02 | 0 |
| 4 | -88.11 | -1.6259E-02 | 6.2125E-02 | 1.8454E-02 | -1.1204E-01 | 1.1497E-01 | -3.7823E-02 | 0 |
| 5 | -58.867 | 3.7601E-03 | 5.43E-02 | -8.5697E-02 | 1.669E-01 | -2.0776E-01 | 1.463E-01 | -3.5416E-02 |
| 6 | -90 | -9.2746E-02 | 1.7729E-02 | -1.0269E-01 | 2.0688E-01 | -2.0044E-01 | 8.1151E-02 | 0 |
| 7 | -27.917 | -1.4658E-01 | 1.1207E-01 | -1.9507E-02 | -1.5641E-01 | 2.2862E-01 | -1.4E-01 | 3.2829E-02 |
| 8 | 24.969 | -2.2498E-01 | 2.488E-01 | -1.6727E-01 | 3.7468E-02 | 1.2702E-02 | -9.3302E-03 | 0 |
| 9 | 1.4162 | -1.6623E-01 | 1.5082E-01 | -7.9538E-02 | 2.1067E-02 | -2.9343E-05 | -1.7802E-03 | 4.3231E-04 |
| 10 | -11.629 | -2.7564E-02 | -1.7887E-02 | 1.3985E-03 | 9.3918E-03 | -6.9034E-03 | 1.7871E-03 | -1.5491E-04 |
| 11 | 90 | 3.8041E-02 | -6.1005E-02 | 3.2389E-02 | -9.6867E-03 | 1.6044E-03 | -1.3547E-04 | 4.5016E-06 |
| 12 | -69.278 | -1.2093E-01 | 1.2187E-02 | 8.5223E-03 | -2.8907E-03 | 3.8813E-04 | -2.4758E-05 | 6.1969E-07 |
| 13 | -7.6911 | -7.3368E-02 | 1.5798E-02 | -1.0468E-03 | -3.8661E-04 | 1.0508E-04 | -1.0052E-05 | 3.4168E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.88 | mm | 0.0195 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.57 | mm | 0.0686 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.03 | mm | 0.296 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -79.32 | mm | 0.635 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.78 | mm | 0.0702 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
