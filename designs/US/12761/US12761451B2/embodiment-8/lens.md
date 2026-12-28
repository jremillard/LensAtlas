# Wide-angle lens, 6 elements, 1.46 mm, f/2.2

- lens: US12761451B2/embodiment-8
- source: US12761451B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.46
- f_number: 2.2
- half_field_deg: 64.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.46 mm at f/2.2, with a half field of 64.9 degrees.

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
- Half field: 64.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8202 | 0.425 | 1.526 / 60.2 | element 1, asphere |
| 2 | 0.8656 | 0.517 | air | asphere |
| 3 | 1.9754 | 0.996 | 1.65 / 21.8 | element 2, asphere |
| 4 | 2.1894 | 0.341 | air | asphere |
| 5 | infinity | 0.005 | air | stop |
| 6 | 3.0842 | 0.619 | 1.544 / 56 | element 3, asphere |
| 7 | -1.3553 | 0.329 | air | asphere |
| 8 | infinity | 0.328 | air |  |
| 9 | -1.897 | 0.485 | 1.544 / 56 | element 4, asphere |
| 10 | -2.8968 | 0.055 | air | asphere |
| 11 | -0.9077 | 0.3 | 1.697 / 16.3 | element 5, asphere |
| 12 | -1.3349 | 0.03 | air | asphere |
| 13 | 1.0909 | 1.244 | 1.544 / 56 | element 6, asphere |
| 14 | -50 | 0.55 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.283 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.18375 | -5.2404231E-02 | 1.8651347E-02 | -2.6986556E-03 | 1.5837543E-04 | 0 | 0 | 0 |
| 2 | -0.970246 | -1.2818921E-01 | -6.095705E-02 | 7.2467951E-02 | -5.4799151E-03 | -3.9260634E-03 | 0 | 0 |
| 3 | -4.85057 | 5.3414486E-02 | -7.9009092E-02 | 9.3142133E-02 | -4.7460041E-02 | 5.8021578E-03 | 0 | 0 |
| 4 | -18.2822 | 3.6330705E-01 | -2.0124062E-02 | 2.6990107E-01 | -1.2637735E+00 | 2.864366E+00 | 0 | 0 |
| 6 | -34.2975 | 1.9161318E-01 | -1.3170214E-01 | -1.9497233E+00 | 1.765101E+01 | -6.2795122E+01 | 8.2040718E+01 | 0 |
| 7 | -13.9205 | -6.9481419E-01 | 2.1069979E+00 | -6.5532656E+00 | 1.4274433E+01 | -1.8659464E+01 | 1.0852647E+01 | 0 |
| 9 | 1 | -1.7168085E-01 | 7.9027663E-01 | -1.8257423E+00 | 3.0573678E+00 | -3.068298E+00 | 1.2193688E+00 | 0 |
| 10 | 1 | -1.0209467E+00 | 3.9497143E+00 | -1.0706878E+01 | 1.6873888E+01 | -1.4479863E+01 | 6.1638369E+00 | -9.8614356E-01 |
| 11 | -0.741884 | 8.9646384E-01 | -6.7490462E-01 | -2.4821865E+00 | 6.9202347E+00 | -7.2654714E+00 | 3.5394877E+00 | -6.6306344E-01 |
| 12 | -0.617502 | 8.8297038E-01 | -1.643246E+00 | 1.8160082E+00 | -1.2042143E+00 | 4.7584743E-01 | -1.0281669E-01 | 9.2905543E-03 |
| 13 | -1.09497 | -2.6981677E-01 | 1.4313579E-01 | -5.2493628E-02 | 1.2146927E-02 | -1.6804092E-03 | 1.2714214E-04 | -4.0449629E-06 |
| 14 | 1 | 3.2375958E-02 | -1.6899688E-02 | 5.1005817E-03 | -1.3295757E-03 | 2.5085638E-04 | -2.6781722E-05 | 1.1549023E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.46 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.24 | mm | 0.0179 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.98 | mm | 0.0878 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.19 | mm | 0.0975 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.72 | mm | 0.0458 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.98 | mm | 0.0158 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
