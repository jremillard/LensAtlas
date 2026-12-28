# Telephoto lens, 4 elements, 17.66 mm, f/3.37

- lens: US12541080B2/embodiment-2
- source: US12541080B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.66
- f_number: 3.37
- half_field_deg: 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly wherein
a total number of lens elements is four, imaging apparatus and electronic device". It has 4 elements
and 8 aspheric surfaces. The focal length is 17.66 mm at f/3.37, with a half field of 10.5 degrees.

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
- Half field: 10.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.762 | air | stop |
| 2 | 4.4146 | 1.714 | 1.534 / 56 | element 1, asphere |
| 3 | -38.0958 | 0.514 | air | asphere |
| 4 | -3.009 | 1.294 | 1.587 / 28.3 | element 2, asphere |
| 5 | -19.3258 | 0.804 | air | asphere |
| 6 | 2.8399 | 1.072 | 1.587 / 28.3 | element 3, asphere |
| 7 | 3.1598 | 0.347 | air | asphere |
| 8 | infinity | 0.371 | air |  |
| 9 | -33.3333 | 0.65 | 1.548 / 45.9 | element 4, asphere |
| 10 | -13.4496 | 6.411 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 5.017 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.356974 | 1.0656493E-03 | -2.4086945E-04 | 1.7597146E-05 | -2.5308376E-06 | -5.238916E-08 | -2.9886803E-08 | 0 |
| 3 | -30.3969 | 1.3028567E-02 | -4.3583951E-03 | 9.9364412E-04 | -1.4095635E-04 | 9.0720693E-06 | -2.9601878E-07 | 1.1376699E-08 |
| 4 | -9.12102 | 8.3380053E-03 | -3.4256944E-03 | 1.3550067E-03 | -3.3035245E-04 | 4.8873407E-05 | -4.1260873E-06 | 1.5294327E-07 |
| 5 | 42.3414 | 6.3759382E-03 | -2.2812547E-03 | 1.2971755E-03 | -4.3296609E-04 | 8.0242745E-05 | -7.5634725E-06 | 2.8411346E-07 |
| 6 | -6.84043 | -3.3027726E-03 | -5.4211141E-03 | 3.4978568E-03 | -1.1968194E-03 | 2.1108356E-04 | -1.7468305E-05 | 4.8307769E-07 |
| 7 | -8.83354 | -1.1826955E-02 | -5.0250207E-04 | 2.4947555E-03 | -1.1095697E-03 | 2.0165019E-04 | -1.3593848E-05 | 1.2948307E-07 |
| 9 | -99 | -2.7491446E-02 | 4.5462541E-03 | 4.7934039E-04 | -4.4508832E-04 | 4.2239542E-05 | 8.6220765E-06 | -1.2790651E-06 |
| 10 | -10.8878 | -1.358941E-02 | 1.9444487E-03 | 2.8956046E-04 | -3.3410812E-04 | 8.3783089E-05 | -9.0093211E-06 | 3.2374979E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.66 | mm | 0.0706 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.51 | mm | 0.0601 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.25 | mm | 0.05 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.33 | mm | 0.171 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 40.67 | mm | 0.325 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
