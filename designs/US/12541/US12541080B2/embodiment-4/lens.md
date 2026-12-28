# Telephoto lens, 4 elements, 18.3 mm, f/3.51

- lens: US12541080B2/embodiment-4
- source: US12541080B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.3
- f_number: 3.51
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly wherein
a total number of lens elements is four, imaging apparatus and electronic device". It has 4 elements
and 8 aspheric surfaces. The focal length is 18.3 mm at f/3.51, with a half field of 10.1 degrees.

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
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.837 | air | stop |
| 2 | 4.6972 | 1.523 | 1.545 / 56.1 | element 1, asphere |
| 3 | 24.5817 | 1.13 | air | asphere |
| 4 | -4.0388 | 1.224 | 1.639 / 23.5 | element 2, asphere |
| 5 | -12.9312 | 1.545 | air | asphere |
| 6 | 2.7131 | 0.65 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.28 | 0.454 | air | asphere |
| 8 | infinity | -0.145 | air |  |
| 9 | 3.8546 | 0.689 | 1.62 / 36.3 | element 4, asphere |
| 10 | 6.9965 | 6.411 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 5.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2855814 | 5.43918937E-04 | 1.17524302E-04 | -5.21537946E-05 | 7.39203529E-06 | 3.26961486E-07 | -8.41620196E-08 | 0 |
| 3 | -97.50803 | 4.92337744E-03 | 1.02310006E-04 | -2.12221262E-04 | 2.20201915E-05 | 1.33890377E-05 | -2.98959287E-06 | 1.53756199E-07 |
| 4 | -7.124465 | 3.72488617E-03 | 9.26455501E-04 | -1.56697614E-03 | 7.33153579E-04 | -1.60913663E-04 | 1.73911385E-05 | -7.77119111E-07 |
| 5 | 23.62088 | 3.4540587E-03 | 2.21349414E-03 | -1.89744511E-03 | 7.70542888E-04 | -1.58625142E-04 | 1.63494038E-05 | -6.69291759E-07 |
| 6 | -5.279537 | -1.26720471E-02 | 8.09070339E-03 | -3.46774076E-03 | 7.85115453E-04 | -9.96227485E-05 | 7.34347834E-06 | -3.0834006E-07 |
| 7 | -6.651058 | -3.01639148E-02 | 1.72487236E-02 | -5.22984942E-03 | 1.08975495E-03 | -2.86507257E-04 | 5.86227076E-05 | -4.56556126E-06 |
| 9 | 1.539564 | -5.97724218E-02 | 1.81837608E-02 | -2.75967062E-03 | 3.22478179E-05 | -1.43759164E-04 | 5.79926284E-05 | -5.53028947E-06 |
| 10 | 3.35331 | -1.58302639E-02 | 1.81771828E-03 | 1.62317822E-03 | -1.18884402E-03 | 3.0471076E-04 | -3.46856908E-05 | 1.44835928E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.3 | mm | 0.0732 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.38 | mm | 0.083 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.72 | mm | 0.0778 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -53.88 | mm | 0.431 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.77 | mm | 0.102 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
