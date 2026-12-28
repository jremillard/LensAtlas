# Zoom lens, 5 elements, 7.57 to 21.39 mm, f/4.2 to 6.24

- lens: US9007697B2/example-4
- source: US9007697B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.57 to 21.39
- f_number: 4.2 to 6.24
- half_field_deg: 33.83 to 12.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 7.57 to 21.39 mm at f/4.2 to 6.24, with a half
field of 33.83 to 12.23 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 7.57 | 4.2 | 33.83 | 21.74 | 7.54 |
| 2 | 21.39 | 6.24 | 12.235 | 2.39 | 21.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1876.4986 | 1.7 | 1.6935 / 53.2 | element 1, asphere |
| 2 | 6.3473 | 2.95 | air | asphere |
| 3 | 9.5225 | 2.36 | 1.61 / 24.8 | element 2 |
| 4 | 19.808 | d4 | air | asphere |
| 5 | infinity | 0.77 | air | stop |
| 6 | 9.4426 | 3.17 | 1.618 / 63.3 | element 3, asphere |
| 7 | -21.2996 | 0.25 | air |  |
| 8 | 55.6927 | 0.91 | 1.68 / 21 | element 4, asphere |
| 9 | 11.5511 | 3.27 | air | asphere |
| 10 | -12.2857 | 1.47 | 1.53389 / 56 | element 5, asphere |
| 11 | -8.1755 | d11 | air | asphere |
| 12 | infinity | 0.91 | 1.5168 / 64.2 |  |
| 13 | infinity | 8.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.8925582 | 1.0134712E-03 | -2.5372115E-04 | 7.5804235E-05 | 1.2778441E-05 | -5.6581202E-06 | -6.2990711E-07 | 2.5344901E-07 |
| 2 | -0.4393855 | -4.2717211E-04 | 1.2593049E-03 | -6.7904394E-04 | 2.2054081E-04 | -2.9489165E-05 | -9.4991526E-07 | 2.5950034E-07 |
| 4 | -0.9359739 | 3.460104E-04 | -4.1702007E-04 | 2.5907829E-04 | -6.6791139E-05 | 2.160709E-06 | 1.6302199E-06 | -8.8859148E-08 |
| 6 | -7.4155017 | -7.5831588E-04 | 1.9278126E-03 | -7.3363678E-04 | 1.5426968E-04 | 1.9155313E-05 | -3.7003234E-06 | -4.8140372E-06 |
| 8 | -9.3998807 | 2.9911714E-03 | -8.4109842E-04 | 5.7593331E-04 | -2.2765784E-04 | -6.5139697E-05 | 5.3001996E-06 | 1.3819953E-05 |
| 9 | -2.3677162 | 2.8487763E-03 | 5.4263721E-04 | 1.2404501E-04 | -2.7681668E-04 | -2.8270192E-05 | 1.1574456E-05 | 7.2262467E-06 |
| 10 | -1.620424 | 2.7245717E-03 | -4.8677068E-05 | -1.4216808E-04 | -7.2701757E-06 | -5.6185952E-06 | -1.1731585E-06 | -1.3942546E-06 |
| 11 | -2.6144219 | 2.4121701E-03 | -9.0836913E-04 | 8.9380592E-05 | 2.2493087E-06 | -1.0357215E-05 | -2.4882905E-06 | 5.5156441E-07 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 5.478482E-09 | -5.2219884E-09 | 3.252143E-10 |
| 2 | 2.4237174E-08 | 4.7692548E-09 | -1.1691669E-09 |
| 4 | -1.631067E-08 | -2.6217261E-09 | 5.3169108E-10 |
| 6 | 1.0051357E-06 | 0 | 0 |
| 8 | -2.1630409E-06 | 0 | 0 |
| 9 | -6.2745081E-07 | 0 | 0 |
| 10 | 1.330194E-06 | 0 | 0 |
| 11 | 4.9104774E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.57 | mm | 0.0303 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 21.39 | mm | 0.0856 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
