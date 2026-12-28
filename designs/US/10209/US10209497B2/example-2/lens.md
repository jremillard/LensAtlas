# Wide-angle lens, 8 elements, 2.354 mm, f/2.3

- lens: US10209497B2/example-2
- source: US10209497B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.354
- f_number: 2.3
- half_field_deg: 56.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 8 elements and 6 aspheric surfaces. The focal length is 2.354 mm at f/2.3, with a half field of
56.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.39276 | 1.014 | 1.79208 / 38.78 | element 1 |
| 2 | 3.43523 | 1.013 | air |  |
| 3 | 18.91385 | 0.563 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.68221 | 2.359 | air | asphere |
| 5 | -27.33371 | 0.676 | 1.59282 / 68.62 | element 3 |
| 6 | 3.79844 | 0.219 | air |  |
| 7 | 4.40991 | 2.254 | 1.883 / 40.76 | element 4 |
| 8 | -14.10456 | 2.337 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 8.0425 | 1.36 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -2.70028 | 0.225 | air | asphere |
| 12 | -4.65731 | 0.563 | 1.77445 / 26.28 | element 6 |
| 13 | 22.47945 | 0.479 | air |  |
| 14 | 6.63617 | 2.226 | 1.497 / 81.54 | element 7 |
| 15 | -3.47707 | 0.225 | air |  |
| 16 | -8.76243 | 1.014 | 1.6336 / 23.61 | element 8, asphere |
| 17 | -32.88801 | 3.023 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 7.8080107E-18 | 5.5687585E-02 | -1.845158E-02 | -2.1880367E-03 | 2.1341449E-03 | 4.7023226E-05 | -1.6148133E-04 |
| 4 | -2.917548 | 2.932014E-03 | 5.4882865E-02 | 1.7516449E-03 | -1.5484078E-02 | 3.1566075E-03 | 2.9433974E-03 | -1.306899E-03 |
| 10 | 0 | 1.7738518E-17 | -2.3126926E-03 | -1.9640344E-02 | 1.7714272E-02 | 2.7718557E-03 | -1.446244E-02 | 1.1878606E-03 |
| 11 | 0 | -4.510094E-17 | 4.9373355E-03 | 1.8761674E-03 | -1.8277235E-02 | 1.7899525E-02 | 1.9985085E-03 | -1.3523877E-02 |
| 16 | 0 | 2.1353475E-18 | -5.8928639E-03 | 5.8042308E-04 | -4.9606302E-04 | -1.9847574E-03 | 4.6209814E-04 | 3.0100961E-04 |
| 17 | 0 | -5.4825378E-19 | 2.3508336E-03 | 1.2108857E-03 | -1.6240194E-03 | -9.0033297E-04 | 2.4955003E-04 | 1.4830458E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | -3.5969531E-06 | 1.0028374E-05 | -1.0714703E-06 |
| 4 | -8.5059608E-05 | 1.0919769E-04 | -1.3417545E-05 |
| 10 | 3.8272484E-03 | 8.2073419E-04 | -1.2845565E-03 |
| 11 | 5.6422038E-03 | 9.2775428E-04 | -7.3575824E-04 |
| 16 | -1.2492274E-04 | -1.4894502E-05 | 8.8559569E-06 |
| 17 | -3.2544388E-05 | -8.8063785E-06 | 2.1372283E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.354 | mm | 0.00942 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
