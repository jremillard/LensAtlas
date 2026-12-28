# Zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 4.6

- lens: US7554748B2/embodiment-4
- source: US7554748B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 9
- f_number: 2.8 to 4.6
- half_field_deg: 32 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tsinghua University from the patent "Zoom lens system". It has 4 elements and 6
aspheric surfaces. The focal length is 4.5 to 9 mm at f/2.8 to 4.6, with a half field of 32 to 17.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 4.5 | 2.8 | 32 | 4.76 | 4.44 |
| 2 | 6.75 | 3.8 | 22.5 | 1.59 | 5.73 |
| 3 | 9 | 4.6 | 17.5 | 0 | 7.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.792 | 0.4 | 1.75398 / 52.43 | element 1 |
| 2 | 3.074 | 1.17 | air |  |
| 3 | 8.985 | 0.68 | 1.7552 / 27.56 | element 2, asphere |
| 4 | 20.829 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 2.187 | 1.27 | 1.69673 / 56.42 | element 3, asphere |
| 7 | -18.339 | 0.21 | air | asphere |
| 8 | -3.085 | 0.68 | 1.80518 / 25.36 | element 4, asphere |
| 9 | -15.12 | d9 | air | asphere |
| 10 | infinity | 0.4 | 1.52308 / 58.57 |  |
| 11 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.52464E-03 | -5.26442E-04 | 1.60681E-04 | -3.40622E-05 |
| 4 | 0 | -6.88161E-03 | 4.7295E-04 | -1.416056E-04 | -2.16651E-06 |
| 6 | 0 | -5.66322E-03 | 5.91466E-03 | -2.71534E-03 | 5.88739E-04 |
| 7 | 0 | -8.1015E-03 | 2.04669E-02 | -3.48009E-03 | -1.45236E-03 |
| 8 | 0 | 4.85359E-02 | 1.68766E-02 | -9.59511E-03 | -3.2613383E-04 |
| 9 | 0 | 6.25605E-02 | 1.85125E-02 | -1.0458E-02 | 3.46141E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 6.75 | mm | 0.027 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 9 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
