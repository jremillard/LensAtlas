# Camera lens, 4 elements, 19.34 mm, f/2.35

- lens: US12730281B2/embodiment-10
- source: US12730281B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.34
- f_number: 2.35
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing system lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 19.34 mm at f/2.35, with a half field of 12 degrees.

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
- Half field: 12.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.26 | air | stop |
| 2 | 7.0228 | 1.85 | 1.744 / 44.7 | element 1, asphere |
| 3 | -12.4474 | 0.611 | air | asphere |
| 4 | -20.7768 | 0.32 | 1.669 / 19.5 | element 2, asphere |
| 5 | 23.7399 | 0.077 | air | asphere |
| 6 | 15.1865 | 0.35 | 1.669 / 19.5 | element 3, asphere |
| 7 | 9.6871 | 0.156 | air | asphere |
| 8 | -9.9717 | 0.386 | 1.544 / 56 | element 4, asphere |
| 9 | 81.1885 | 0.95 | air | asphere |
| 10 | infinity | 0.3 | air |  |
| 11 | infinity | 19.084 | 1.603 / 60.6 |  |
| 12 | infinity | 0.1 | air |  |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.115 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.15051 | 5.6144605E-04 | 4.2200183E-05 | -1.2827875E-05 | 1.2557392E-06 | -4.8125377E-08 | -2.9406646E-10 | 4.0409154E-11 |
| 3 | 5.34666 | 8.5272872E-03 | -1.6140726E-03 | 2.1945485E-04 | -1.833474E-05 | 9.1589385E-07 | -2.5388841E-08 | 3.0790101E-10 |
| 4 | -59.5872 | 2.640199E-02 | -1.1732207E-02 | 2.7403533E-03 | -3.7037073E-04 | 2.8975174E-05 | -1.1022345E-06 | -2.338917E-09 |
| 5 | 44.4045 | 1.5169544E-02 | -1.4399265E-02 | 5.1120714E-03 | -6.6200378E-04 | -3.9261079E-05 | 2.3467299E-05 | -3.2064075E-06 |
| 6 | 10.0124 | 4.7017084E-03 | -1.4629903E-02 | 7.6013469E-03 | -1.7753482E-03 | 2.199986E-04 | -1.3836233E-05 | 2.5218724E-07 |
| 7 | 2.59295 | 1.4044062E-02 | -1.2468603E-02 | 5.6590638E-03 | -1.6183279E-03 | 3.1066871E-04 | -3.8885101E-05 | 2.9912506E-06 |
| 8 | -86.5687 | 2.4813054E-02 | -4.4340681E-04 | 1.8356623E-04 | -5.2803345E-04 | 2.0499422E-04 | -3.7687505E-05 | 3.7747607E-06 |
| 9 | 99 | 2.7747011E-02 | -1.9547907E-03 | 1.5107255E-03 | -1.0338611E-03 | 3.1139638E-04 | -5.2079543E-05 | 5.0796682E-06 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 2 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 1.7052562E-09 | -4.2602359E-11 | 0 |
| 5 | 2.1880933E-07 | -7.6192394E-09 | 1.0670184E-10 |
| 6 | 1.5469153E-08 | -6.5540787E-10 | 0 |
| 7 | -1.2583763E-07 | 2.1554333E-09 | 0 |
| 8 | -1.9829176E-07 | 4.2713538E-09 | 0 |
| 9 | -2.7172444E-07 | 6.1732169E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.34 | mm | 0.0774 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.29 | mm | 0.0503 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.51 | mm | 0.132 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -41.03 | mm | 0.328 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.3 | mm | 0.13 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
