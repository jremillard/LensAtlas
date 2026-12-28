# Zoom lens, 5 elements, 10.04 to 15.01 mm, f/2.8 to 4

- lens: US12210143B2/embodiment-2
- source: US12210143B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.04 to 15.01
- f_number: 2.8 to 4
- half_field_deg: 15.9 to 9.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by LARGAN PRECISION CO., LTD. from the patent "Image system lens assembly, image
capturing unit and electronic device". It has 5 elements and 8 aspheric surfaces. The focal length
is 10.04 to 15.01 mm at f/2.8 to 4, with a half field of 15.9 to 9.5 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 10.04 | 2.8 | 15.9 | 4.042 | 3.492 | 1.247 |
| 2 | 15.01 | 4 | 9.5 | 1.203 | 0.132 | 7.446 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.376 | air |  |
| 2 | 5.3844 | 1.625 | 1.545 / 56.1 | element 1, asphere |
| 3 | 11.9925 | 0.743 | air | asphere |
| 4 | 6.5623 | 0.6 | 1.614 / 26 | element 2, asphere |
| 5 | 3.2009 | d5 | air | asphere |
| 6 | infinity | -0.105 | air | stop |
| 7 | 9.4625 | 2.424 | 1.803 / 46.8 | element 3 |
| 8 | -11.5128 | d8 | air |  |
| 9 | 11.093 | 1 | 1.669 / 19.5 | element 4, asphere |
| 10 | 7.4006 | 0.265 | air | asphere |
| 11 | 10.3336 | 0.6 | 1.544 / 56 | element 5, asphere |
| 12 | 5.1335 | 0.157 | air | asphere |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.09707 | -1.23067E-04 | -2.44136E-04 | 1.5385E-05 | -3.31181E-06 | 1.82042E-07 | -1.35754E-09 | -2.83426E-10 |
| 3 | -4.03044 | -3.03914E-03 | -1.04433E-04 | 1.47558E-05 | -8.52587E-06 | 9.32647E-07 | -3.97576E-08 | 8.51756E-10 |
| 4 | 2.74235 | 1.02144E-02 | -2.62362E-03 | 3.73409E-04 | 2.16759E-06 | -1.52807E-05 | 2.95345E-06 | -3.53315E-07 |
| 5 | -0.176335 | 1.22336E-02 | -2.35384E-03 | -3.60038E-04 | 4.49769E-04 | -1.21916E-04 | 9.36372E-06 | 6.68184E-08 |
| 9 | -22.983 | -2.40593E-05 | -2.12248E-04 | 2.74701E-03 | -1.60921E-03 | 3.8231E-04 | -3.23594E-05 | 0 |
| 10 | 5.02212 | -1.86465E-02 | 1.79724E-02 | 1.3201E-03 | -3.28753E-03 | 7.56879E-04 | -4.17469E-05 | 0 |
| 11 | -7.78055 | -3.02787E-02 | 3.75468E-02 | -1.19738E-02 | 6.65059E-04 | 4.84591E-04 | -1.69267E-04 | 1.79412E-05 |
| 12 | -6.76335 | -1.18266E-02 | 2.11311E-02 | -1.6941E-02 | 8.01155E-03 | -2.39402E-03 | 3.80491E-04 | -2.47224E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | -1.77976E-11 |
| 4 | 2.05189E-08 |
| 5 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.04 | mm | 0.0402 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.5 | mm | 0.132 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.92 | mm | 0.0874 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.82 | mm | 0.0546 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -37.28 | mm | 0.298 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -19.55 | mm | 0.156 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.01 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- Zoom lens; the states with the object at infinity are given.
