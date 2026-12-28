# Wide-angle lens, 4 elements, 1.6 mm, f/2.42

- lens: US12710621B2/embodiment-8
- source: US12710621B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.6
- f_number: 2.42
- half_field_deg: 50.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photography optical lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.6 mm at f/2.42, with a half field of 50.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.025 | air | stop |
| 2 | 0.7521 | 0.184 | 1.497 / 81.6 | element 1, asphere |
| 3 | 1.9766 | 0.075 | air | asphere |
| 4 | infinity | 0.107 | air |  |
| 5 | -2.7017 | 0.117 | 1.669 / 19.5 | element 2, asphere |
| 6 | -6.4047 | 0.058 | air | asphere |
| 7 | -4.5349 | 0.204 | 1.544 / 56 | element 3, asphere |
| 8 | -1.5857 | 0.096 | air | asphere |
| 9 | infinity | 0.406 | air |  |
| 10 | 0.645 | 0.411 | 1.534 / 56 | element 4, asphere |
| 11 | 0.5214 | 0.476 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0434407 | -4.97358905E-01 | 3.61286284E+01 | -1.293234E+03 | 2.82920624E+04 | -3.71567078E+05 | 2.81732688E+06 | -1.11914299E+07 |
| 3 | 1.34708 | 8.22021473E-01 | -5.47568094E+01 | 1.93151038E+03 | -4.45066533E+04 | 6.36918187E+05 | -5.43841625E+06 | 2.51429822E+07 |
| 5 | 5.51751 | -1.62456908E+00 | 1.12163979E+02 | -6.22560189E+03 | 1.82395833E+05 | -3.34399349E+06 | 3.97585286E+07 | -3.05875468E+08 |
| 6 | 26.6934 | 1.57222562E+00 | -3.94857477E+01 | 3.44254478E+02 | -3.49954511E+03 | 8.16625247E+04 | -1.43115719E+06 | 1.43219952E+07 |
| 7 | 27.7568 | 4.29365314E+00 | -1.84202972E+02 | 4.41069618E+03 | -6.77718194E+04 | 6.98103216E+05 | -4.90050782E+06 | 2.34233253E+07 |
| 8 | 1.5824 | -1.02562413E+00 | -1.79558529E+00 | -1.11974239E+02 | 6.27882414E+03 | -1.13727179E+05 | 1.16964728E+06 | -7.73021158E+06 |
| 10 | -3.64787 | -1.62616368E+00 | 7.73173917E+00 | -3.36127592E+01 | 8.9623022E+01 | -1.51926572E+02 | 1.72694534E+02 | -1.34962308E+02 |
| 11 | -1.15927 | -2.07286651E+00 | 5.30625991E+00 | -1.23892883E+01 | 2.37942373E+01 | -3.60788883E+01 | 4.14027402E+01 | -3.48099684E+01 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 2 | 1.76302782E+07 | 0 | 0 | 0 | 0 | 0 |
| 3 | -4.81445701E+07 | 0 | 0 | 0 | 0 | 0 |
| 5 | 1.46611866E+09 | -3.96746453E+09 | 4.61454136E+09 | 0 | 0 | 0 |
| 6 | -8.42890456E+07 | 2.91221755E+08 | -5.4657203E+08 | 4.29139099E+08 | 0 | 0 |
| 7 | -7.47844703E+07 | 1.5219545E+08 | -1.7811291E+08 | 9.1021424E+07 | 0 | 0 |
| 8 | 3.43498711E+07 | -1.03833416E+08 | 2.10657561E+08 | -2.74437975E+08 | 2.07349532E+08 | -6.90272692E+07 |
| 10 | 7.27294235E+01 | -2.6550557E+01 | 6.26908217E+00 | -8.63896768E-01 | 5.27699598E-02 | 0 |
| 11 | 2.09909553E+01 | -8.90352302E+00 | 2.58178711E+00 | -4.86049389E-01 | 5.34521231E-02 | -2.60371592E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.07 | mm | 0.0566 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.38 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 32.24 | mm | 0.258 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
