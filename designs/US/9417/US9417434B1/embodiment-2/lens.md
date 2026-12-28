# Miniature camera lens, 6 elements, 4.82 mm, f/2.6

- lens: US9417434B1/embodiment-2
- source: US9417434B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.82
- f_number: 2.6
- half_field_deg: 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.82 mm at f/2.6, with a half field of 22.1 degrees.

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
- Half field: 22.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop |
| 2 | 1.457 | 0.615 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.214 | 0.055 | air | asphere |
| 4 | 7.114 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.528 | 0.257 | air | asphere |
| 6 | 1.933 | 0.741 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.852 | 0.423 | air | asphere |
| 8 | -1.545 | 0.266 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.204 | 0.307 | air | asphere |
| 10 | -2.857 | 0.488 | 1.544 / 55.9 | element 5, asphere |
| 11 | -19.801 | 0.05 | air | asphere |
| 12 | -43.29 | 0.985 | 1.64 / 23.3 | element 6, asphere |
| 13 | -17.974 | 0.2 | air | asphere |
| 14 | infinity | 0.248 | 1.517 / 64.2 |  |
| 15 | infinity | 0.167 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.12718 | -1.286E-02 | -2.4541E-02 | 3.4839E-02 | -8.6955E-02 | 7.304E-02 | -4.0788E-02 |
| 3 | -1 | -8.9762E-02 | 1.3323E-01 | -6.7839E-02 | -1.7173E-01 | 1.8997E-01 | -6.3126E-02 |
| 4 | 39.195 | -1.7783E-01 | 3.5819E-01 | -2.8381E-01 | 5.9882E-03 | 1.5542E-01 | -7.423E-02 |
| 5 | -14.625 | -6.8729E-02 | 2.4564E-01 | -1.6044E-01 | 9.075E-02 | 4.6076E-02 | -3.3975E-03 |
| 6 | -1 | -1.1279E-01 | 6.1066E-02 | -9.7025E-03 | 6.2132E-02 | -2.676E-02 | 3.6183E-02 |
| 7 | 1.5009 | -5.9968E-02 | -1.3833E-01 | 3.6815E-02 | -2.3661E-02 | -6.6385E-02 | 7.2648E-02 |
| 8 | -1 | 4.7078E-02 | -4.636E-01 | 2.8867E-01 | -4.6729E-01 | 2.4733E-01 | 1.1586E-02 |
| 9 | 1.6409 | 1.7804E-01 | -2.7335E-01 | 1.6811E-01 | -9.7365E-03 | 4.8078E-03 | 1.2087E-03 |
| 10 | -17.541 | -3.0692E-01 | -2.3638E-02 | -8.7088E-03 | -3.2491E-02 | -5.5958E-02 | 9.4652E-02 |
| 11 | -1 | -1.962E-01 | 5.704E-02 | 2.0452E-04 | -2.2124E-02 | 1.7412E-02 | -3.8062E-03 |
| 12 | -50 | 1.1646E-02 | 8.2207E-03 | -6.0496E-03 | 9.6119E-04 | 1.3237E-04 | -5.8389E-05 |
| 13 | -90 | 8.2326E-03 | 8.9025E-04 | -3.0102E-03 | 8.6102E-04 | -1.4336E-04 | 8.1231E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.82 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.25 | mm | 0.05 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.27 | mm | 0.0502 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.59 | mm | 0.0767 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 47.32 | mm | 0.379 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
