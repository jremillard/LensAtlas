# Wide-angle lens, 6 elements, 2.68 mm, f/2.3

- lens: US9933598B2/example-2
- source: US9933598B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.3
- half_field_deg: 57.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 6 elements and 6 aspheric surfaces. The focal length is 2.68 mm at f/2.3, with a half field of
57.4 degrees.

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
- Half field: 57.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.148 | 1 | 1.804 / 46.58 | element 1 |
| 2 | 4.057 | 1.5074 | air |  |
| 3 | 56.3603 | 0.979 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.8855 | 1.8527 | air | asphere |
| 5 | -125000 | 2.0453 | 1.804 / 46.58 | element 3 |
| 6 | -6.6789 | 1.7783 | air |  |
| 7 | infinity | 0.8487 | air | stop |
| 8 | -39.1619 | 1.2 | 1.53112 / 55.3 | element 4, asphere |
| 9 | -11.2414 | 0.8753 | air | asphere |
| 10 | 4.3505 | 2.7492 | 1.61881 / 63.85 | element 5, asphere |
| 11 | -3.3303 | 0.135 | air | asphere |
| 12 | -4.4089 | 1.0105 | 1.92286 / 18.9 | element 6 |
| 13 | -57.9408 | 3.8682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.2301946E-18 | 2.7180914E-02 | -1.1486177E-02 | 2.7156749E-03 | -2.423532E-04 | -1.8511901E-04 | 6.4033603E-05 |
| 4 | 0 | 6.1742992E-18 | 3.0182418E-02 | -9.6427394E-03 | 3.1245738E-03 | -4.4139666E-04 | -4.2756046E-04 | 6.4189346E-05 |
| 8 | 0 | -2.4380374E-17 | -3.8356292E-03 | -1.1029338E-02 | 1.5400501E-02 | -9.7081626E-03 | 1.43231E-03 | 9.3783844E-04 |
| 9 | 0 | -5.1746399E-17 | -1.6057846E-02 | -3.2040098E-03 | 7.4058969E-03 | -4.1098711E-03 | 6.4374836E-04 | 2.1569772E-04 |
| 10 | 0 | 0 | -8.183747E-03 | -5.1940199E-04 | 1.9668779E-03 | -4.5759219E-04 | -1.1655313E-04 | 7.5297509E-05 |
| 11 | 0 | 0 | 8.1284816E-03 | 2.2511619E-03 | -2.7505922E-03 | 1.2355379E-03 | -1.8247034E-05 | -1.3689137E-04 |

| surface | A10 |
|---|---|
| 3 | -6.1329234E-06 |
| 4 | 9.2727708E-06 |
| 8 | -3.3726212E-04 |
| 9 | -7.9930065E-05 |
| 10 | -8.2799491E-06 |
| 11 | 3.4250884E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
