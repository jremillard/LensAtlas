# Wide-angle lens, 8 elements, 2.66 mm, f/2.25

- lens: US12681273B2/embodiment-6
- source: US12681273B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.66
- f_number: 2.25
- half_field_deg: 75.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 12 aspheric surfaces. The focal length
is 2.66 mm at f/2.25, with a half field of 75.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.7391 | 1.249 | 1.772 / 49.6 | element 1 |
| 2 | 2.0552 | 0.931 | air |  |
| 3 | 21.6584 | 0.5 | 1.671 / 19.5 | element 2, asphere |
| 4 | 20.6384 | 0.348 | air | asphere |
| 5 | infinity | 0.077 | air |  |
| 6 | -5.1391 | 1.112 | 1.614 / 25.7 | element 3, asphere |
| 7 | -4.2555 | 0.878 | air | asphere |
| 8 | infinity | 0.101 | air | stop |
| 9 | -13.5165 | 1.33 | 1.693 / 53.2 | element 4, asphere |
| 10 | -3.2349 | 0.673 | air | asphere |
| 11 | infinity | 0 | air |  |
| 12 | 5.2873 | 2.123 | 1.545 / 56 | element 5, asphere |
| 13 | -2.0243 | 0.031 | 1.485 / 53.2 | element 6, asphere |
| 14 | -2.0468 | 0.5 | 1.671 / 19.5 | element 7, asphere |
| 15 | -12.6155 | 1.477 | air | asphere |
| 16 | 8.5809 | 1.25 | 1.545 / 56 | element 8, asphere |
| 17 | 9.7934 | 0.1 | air | asphere |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 1.186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 48.9456 | 5.10574E-02 | -2.054774E-05 | -1.724157E-02 | 1.611481E-02 | -8.573664E-03 | 2.172241E-03 | -2.038968E-04 |
| 4 | 35.0097 | 8.557804E-02 | -5.20861E-04 | -1.805787E-02 | 2.284483E-02 | -1.440578E-02 | 2.946634E-03 | 1.385266E-05 |
| 6 | -1.33324 | 4.783552E-02 | -1.580102E-02 | 2.475774E-02 | -2.451843E-02 | 1.696597E-02 | -7.06923E-03 | 1.217285E-03 |
| 7 | 0.704642 | 2.929627E-02 | -5.266842E-03 | 4.992716E-03 | -2.630648E-03 | 5.662343E-04 | 2.080446E-05 | -5.054052E-06 |
| 9 | 77.716 | 1.377387E-02 | -4.637716E-03 | 3.113105E-04 | 1.024359E-05 | -1.783204E-18 | 0 | 0 |
| 10 | 0.392345 | -1.110295E-03 | -1.568067E-03 | -2.389469E-04 | 1.483542E-04 | -4.850254E-05 | 0 | 0 |
| 12 | -6.68159 | 1.340618E-03 | -9.347566E-04 | -2.51019E-04 | 4.034027E-04 | -1.76878E-04 | 3.965157E-05 | -3.892958E-06 |
| 13 | -0.530768 | 1.231687E-01 | -2.81273E-01 | 3.131491E-01 | -1.935014E-01 | 6.737577E-02 | -1.232865E-02 | 9.204525E-04 |
| 14 | -0.425817 | 4.666722E-02 | -9.403574E-02 | 1.072851E-01 | -6.677982E-02 | 2.313137E-02 | -4.197472E-03 | 3.119909E-04 |
| 15 | -65.6531 | -7.841978E-03 | 2.594508E-03 | -6.675814E-04 | 7.023099E-05 | 5.090968E-06 | -7.285429E-07 | 1.445342E-08 |
| 16 | -90 | -6.052548E-03 | -6.894282E-03 | 2.67819E-03 | -6.795675E-04 | 1.07242E-04 | -8.463607E-06 | 2.455272E-07 |
| 17 | -19.0038 | -1.07138E-02 | -5.363944E-04 | 1.196022E-04 | -1.788869E-05 | 9.656823E-07 | 1.305735E-07 | -1.199003E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.66 | mm | 0.0106 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -812.96 | mm | 6.5 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 27.26 | mm | 0.218 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.82 | mm | 0.0466 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.71 | mm | 0.0297 | printed | TABLE-US-00015 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 93.3 | mm | 0.746 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
