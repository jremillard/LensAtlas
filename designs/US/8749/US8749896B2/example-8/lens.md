# Miniature camera lens, 6 elements, 4.532 mm, f/2.38

- lens: US8749896B2/example-8
- source: US8749896B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.532
- f_number: 2.38
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus
provided with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
4.532 mm at f/2.38, with a half field of 37.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.38 (focal length divided by entrance pupil diameter).
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.099 | air | stop |
| 2 | 1.8609 | 0.748 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 5.7157 | 0.207 | air | asphere |
| 4 | 6.8070 | 0.36 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.4950 | 0.115 | air | asphere |
| 6 | 4.1363 | 0.568 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -10.4865 | 0.489 | air | asphere |
| 8 | -2.8375 | 0.486 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -1.9578 | 0.104 | air | asphere |
| 10 | 4.5681 | 0.49 | 1.63351 / 23.63 | element 5, asphere |
| 11 | 2.8568 | 0.341 | air | asphere |
| 12 | 3.8981 | 0.644 | 1.53391 / 55.89 | element 6, asphere |
| 13 | 1.7249 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.51633 / 64.14 | filter or cover glass |
| 15 | infinity | 0.153 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.1833952 | -1.535983E-02 | 1.062307E-01 | -2.735594E-01 | 3.710392E-01 | -2.228176E-01 | 4.345251E-02 | -2.29902E-03 | 7.523693E-03 |
| 3 | 12.38125 | -2.954144E-03 | -5.939095E-02 | 7.662023E-02 | -1.255806E-01 | 1.339711E-01 | -8.297518E-02 | 5.792007E-02 | -3.927949E-02 |
| 4 | 13.74225 | 1.908019E-02 | -3.226306E-01 | 7.046475E-01 | -1.583125E+00 | 2.119043E+00 | -1.413805E+00 | 3.795057E-01 | -2.7678E-02 |
| 5 | -41.17926 | 6.444093E-02 | -1.76977E-01 | 9.729473E-01 | -2.649801E+00 | 3.466974E+00 | -2.251533E+00 | 6.458755E-01 | -4.795414E-02 |
| 6 | 0.103277 | -6.762854E-03 | -1.086774E-02 | -7.762822E-02 | 1.976697E-01 | -2.576459E-01 | 1.747149E-01 | -3.964381E-02 | -1.287409E-03 |
| 7 | 33.24725 | -1.124859E-01 | 7.187649E-01 | -2.357139E+00 | 4.518286E+00 | -5.352693E+00 | 3.904846E+00 | -1.660437E+00 | 3.264048E-01 |
| 8 | 0.546489 | 3.938132E-02 | 2.206815E-02 | 1.262596E-01 | -3.621144E-01 | 3.882727E-01 | -1.98495E-01 | 3.430175E-02 | 1.410283E-03 |
| 9 | -17.3392 | 4.116578E-02 | -1.71799E-01 | -8.707967E-03 | 3.118141E-01 | -4.017454E-01 | 2.591826E-01 | -8.329985E-02 | 9.987172E-03 |
| 10 | -0.3453547 | 3.838282E-02 | -1.325073E-01 | 1.473555E-02 | 2.562314E-02 | -1.410064E-02 | -1.222629E-03 | 2.003821E-03 | -6.177371E-05 |
| 11 | -46.40462 | -8.309463E-04 | -3.636417E-02 | -1.524374E-02 | 2.988287E-03 | 2.618097E-03 | 1.766902E-04 | -6.381131E-05 | -2.179057E-05 |
| 12 | -2.633643 | 2.298209E-03 | -3.770349E-01 | 2.113827E-01 | 4.60004E-04 | -2.846389E-02 | 1.062647E-02 | -2.175739E-03 | 2.116734E-04 |
| 13 | -6.542275 | 5.42909E-02 | -2.517593E-01 | 1.913115E-01 | -5.588356E-02 | -1.108359E-03 | 5.527084E-03 | -1.638062E-03 | 1.718173E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.532 | mm | 0.0181 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
