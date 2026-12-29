# Miniature camera lens, 6 elements, 2.88 mm

- lens: US9423594B2/example-8
- source: US9423594B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.85
- half_field_deg: 49.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.7949 | 0.37 | 1.53385 / 53.84 | element 1, asphere |
| 2 | -2.3757 | 0.07 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 2.9491 | 0.99 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -0.9491 | 0.08 | air | asphere |
| 6 | -1.5233 | 0.3 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -70.2251 | 0.83 | air | asphere |
| 8 | -0.7297 | 0.46 | 1.53385 / 53.84 | element 4, asphere |
| 9 | -0.9768 | 0.07 | air | asphere |
| 10 | 4.3233 | 0.5 | 1.53385 / 53.84 | element 5, asphere |
| 11 | 3.5045 | 0.07 | air | asphere |
| 12 | 1.0752 | 0.61 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.3535 | 0.4 | air | asphere |
| 14 | infinity | 0.15 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.74819584 | 4.5677963E-03 | 5.2987912E-03 | -3.7187538E-04 | 1.8376162E-03 | 1.1427455E-03 | -2.6545576E-02 | 2.0851816E-02 |
| 2 | -1.39872107 | 2.6372508E-03 | -2.4931391E-03 | 6.5322285E-03 | 1.6592532E-02 | -4.8912688E-02 | 1.0233375E-01 | -1.7829243E-01 |
| 4 | -23.716976 | -2.7989875E-02 | 2.314914E-01 | -5.1417942E-01 | 4.34669E-01 | -1.0611079E-01 | -5.3041109E-01 | 5.4304347E-01 |
| 5 | -0.35232161 | 2.0318041E-01 | -2.918138E-02 | 1.1850423E-01 | -2.2908833E-01 | -1.001047E-01 | 7.0646755E-02 | -1.0091471E-01 |
| 6 | -6.1007328 | 1.6265245E-01 | -1.8830803E-01 | 8.9482095E-02 | -3.2192837E-01 | -1.3868517E-01 | 2.6422129E-01 | -2.331743E-02 |
| 7 | -9.2588102 | 2.5501972E-02 | -9.1779694E-02 | 4.3345154E-01 | -9.9439338E-01 | 8.6460156E-01 | -2.4786602E-01 | -2.9041788E-02 |
| 8 | -1.07256874 | -2.2709486E-01 | 1.1139688E+00 | -3.1335697E+00 | 5.095822E+00 | -4.2054241E+00 | 1.2429345E+00 | 4.5887288E-01 |
| 9 | -0.78966262 | -2.4030932E-01 | 7.9655074E-01 | -1.7657084E+00 | 1.9882854E+00 | -9.780057E-01 | -6.9431572E-02 | 2.7057923E-01 |
| 10 | -0.62690479 | 9.5133168E-02 | -6.8424333E-02 | -1.9400291E-02 | -2.1842213E-03 | 5.5357945E-04 | 7.6330734E-04 | 1.9714675E-04 |
| 11 | -0.25556421 | 1.871599E-02 | -3.2830275E-02 | -5.2820515E-03 | -3.4058711E-03 | -1.0919924E-03 | -3.5535189E-04 | 6.0525316E-05 |
| 12 | -1.44339551 | 3.2082013E-02 | -5.2862005E-01 | 4.7124758E-01 | -1.3986873E-01 | -4.1082607E-02 | 4.2397918E-02 | -1.132069E-02 |
| 13 | -8.3682322 | 1.3617212E-01 | -2.5863312E-01 | 1.1924014E-01 | 3.0578214E-02 | -5.9958876E-02 | 2.757297E-02 | -5.609617E-03 |

| surface | A10 |
|---|---|
| 1 | 1.0622765E-02 |
| 2 | 1.8934874E-01 |
| 4 | -1.0225457E-01 |
| 5 | 2.518536E-01 |
| 6 | 9.6985768E-02 |
| 7 | 6.5951084E-03 |
| 8 | -2.8840731E-01 |
| 9 | -6.3040835E-02 |
| 10 | -7.9998275E-04 |
| 11 | 2.4556044E-04 |
| 12 | 1.037017E-03 |
| 13 | 4.1897646E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.96 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
