# Miniature camera lens, 5 elements, 4.126 mm, f/2.17

- lens: US9664880B2/example-8
- source: US9664880B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.126
- f_number: 2.17
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.126
mm at f/2.17, with a half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.209 | air | stop |
| 2 | 1.54063 | 0.729 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -10.36558 | 0.047 | air | asphere |
| 4 | -81.40133 | 0.274 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.57836 | 0.471 | air | asphere |
| 6 | 56.2963 | 0.276 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 38.26612 | 0.299 | air | asphere |
| 8 | -2.37851 | 0.684 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -0.9882 | 0.29 | air | asphere |
| 10 | 3.88891 | 0.304 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.00445 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.626 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0964217 | 1.8111977E-01 | -3.598044E+00 | 3.5426681E+01 | -2.2482978E+02 | 9.8716194E+02 | -3.0959987E+03 | 7.0762414E+03 |
| 3 | 19.73237 | -8.8269323E-02 | 6.4498212E-01 | -3.4434705E+00 | 9.4468743E+00 | -9.5797819E+00 | -4.6500667E+00 | 1.3085822E+01 |
| 4 | -342923.85 | -2.3099988E-01 | 1.3981511E-01 | 9.9556901E+00 | -9.0271704E+01 | 4.4138557E+02 | -1.4138295E+03 | 3.2059466E+03 |
| 5 | 1.4557393 | -1.6400227E-01 | 7.9112303E-01 | -1.9971401E+00 | 8.5596328E-01 | 7.9093611E+00 | -1.5602071E+01 | 6.9667558E+00 |
| 6 | -1061301.4 | 1.6580867E-01 | -2.9797931E+00 | 8.2803906E+00 | -7.6430247E+00 | -9.1900063E+00 | 2.3019753E+01 | -6.9972727E+00 |
| 7 | 1176.7077 | -5.7266526E-01 | 3.8983328E+00 | -2.5946356E+01 | 1.1923649E+02 | -3.9341493E+02 | 9.4995773E+02 | -1.6905713E+03 |
| 8 | -8.3590236 | -2.0569254E-01 | 1.1330223E+00 | -7.5011781E+00 | 3.1979287E+01 | -9.3158547E+01 | 1.9616651E+02 | -3.0446593E+02 |
| 9 | -3.776992 | -2.6468158E-01 | -2.1304226E-01 | 4.3367228E+00 | -1.8531752E+01 | 4.8229163E+01 | -8.7566336E+01 | 1.1651186E+02 |
| 10 | -196.43736 | -2.772211E-03 | -9.7319844E-01 | 3.4258916E+00 | -7.9807177E+00 | 1.4358314E+01 | -1.9321825E+01 | 1.8942948E+01 |
| 11 | -3.8519647 | -7.6540088E-01 | 1.546662E+00 | -2.1708106E+00 | 3.2742218E+00 | -4.9845669E+00 | 6.067474E+00 | -5.3967696E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -1.1895744E+04 | 1.4624068E+04 | -1.2809922E+04 | 7.5615929E+03 | -2.6873799E+03 | 4.3277675E+02 |
| 3 | -2.9626469E+00 | 1.3912222E+01 | -5.4219208E+01 | 6.189866E+01 | -2.8153015E+01 | 4.073571E+00 |
| 4 | -5.3236328E+03 | 6.4838074E+03 | -5.6366875E+03 | 3.2958717E+03 | -1.1545154E+03 | 1.8209437E+02 |
| 5 | 7.8819373E-01 | 1.1732135E+01 | -1.5114647E+01 | -2.7736605E+00 | 9.7506522E+00 | -3.0336118E+00 |
| 6 | -9.0310657E+00 | -1.2214095E+01 | 3.3467965E+01 | -2.0875165E+01 | 3.6134084E+00 | 1.4553181E-01 |
| 7 | 2.2102047E+03 | -2.0923102E+03 | 1.3922676E+03 | -6.1625434E+02 | 1.6281322E+02 | -1.9486857E+01 |
| 8 | 3.4848464E+02 | -2.9104686E+02 | 1.7326385E+02 | -7.0008483E+01 | 1.7263596E+01 | -1.9626633E+00 |
| 9 | -1.1462425E+02 | 8.2167087E+01 | -4.1539228E+01 | 1.3970622E+01 | -2.7893297E+00 | 2.4798436E-01 |
| 10 | -1.3378684E+01 | 6.7106704E+00 | -2.3250736E+00 | 5.2825855E-01 | -7.0917072E-02 | 4.2860896E-03 |
| 11 | 3.4438499E+00 | -1.5622278E+00 | 4.928973E-01 | -1.0300581E-01 | 1.2828732E-02 | -7.2040854E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.126 | mm | 0.0165 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.516 | mm | 0.0201 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.94 | mm | 0.0315 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -189.726 | mm | 1.52 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.644 | mm | 0.0212 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.581 | mm | 0.0206 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.366 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
