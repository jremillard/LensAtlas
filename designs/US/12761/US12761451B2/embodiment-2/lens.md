# Wide-angle lens, 6 elements, 1.62 mm, f/2.3

- lens: US12761451B2/embodiment-2
- source: US12761451B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.62
- f_number: 2.3
- half_field_deg: 62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.62 mm at f/2.3, with a half field of 62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3025 | 0.345 | 1.511 / 56.8 | element 1, asphere |
| 2 | 0.8933 | 0.872 | air | asphere |
| 3 | infinity | -0.175 | air |  |
| 4 | 2.3818 | 0.992 | 1.642 / 22.5 | element 2, asphere |
| 5 | 6.1128 | 0.063 | air | asphere |
| 6 | infinity | 0.042 | air | stop |
| 7 | -35.5661 | 0.866 | 1.511 / 56.8 | element 3, asphere |
| 8 | -100 | 0.04 | air | asphere |
| 9 | infinity | 0.031 | air |  |
| 10 | 1.8491 | 1.146 | 1.518 / 58.9 | element 4, asphere |
| 11 | -2.3871 | 0.065 | air | asphere |
| 12 | -0.9132 | 0.446 | 1.697 / 16.3 | element 5, asphere |
| 13 | -1.6332 | 0.03 | air | asphere |
| 14 | 1.2013 | 1.331 | 1.544 / 56 | element 6, asphere |
| 15 | 3.4946 | 0.3 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.3 | air |  |
| 18 | infinity | 0.3 | 1.517 / 64.2 |  |
| 19 | infinity | 0.238 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.07158 | -1.8779868E-02 | -2.1803455E-03 | 1.8669603E-03 | -2.0627705E-04 | 0 | 0 | 0 |
| 2 | -0.962115 | -5.6504184E-02 | 3.9294021E-02 | -1.7036441E-01 | 1.2560102E-01 | -2.7320381E-02 | 0 | 0 |
| 4 | -5.30801 | 3.5583707E-02 | -1.5780094E-02 | -6.5709793E-02 | 9.9696507E-02 | -3.6264714E-02 | 0 | 0 |
| 5 | -74.2363 | 1.9211748E-01 | 1.4288712E-01 | 5.941472E-01 | -2.5720847E+00 | 9.7058084E+00 | 0 | 0 |
| 7 | -87.8911 | 1.872446E-01 | -8.4419042E-01 | 8.4882473E+00 | -3.5350149E+01 | 7.8946831E+01 | -6.9065083E+01 | 0 |
| 8 | 5 | -8.4321355E-01 | 2.6857155E+00 | -5.5110044E+00 | 6.7511053E+00 | -4.7023035E+00 | 1.5264981E+00 | 0 |
| 10 | -32.2314 | -2.8023548E-01 | 8.2079439E-01 | -1.1055832E+00 | 7.8203664E-01 | -2.7219436E-01 | 3.7974274E-02 | 0 |
| 11 | -4.83943 | -1.4133905E-01 | -2.5223899E-01 | 8.4916884E-01 | -1.0580988E+00 | 6.8365712E-01 | -2.3222745E-01 | 3.4566759E-02 |
| 12 | -0.82273 | 8.5734157E-01 | -1.4418577E+00 | 1.9591056E+00 | -1.8232369E+00 | 9.8305072E-01 | -2.6412096E-01 | 2.5997228E-02 |
| 13 | -0.443422 | 4.013224E-01 | -3.534156E-01 | 2.6081583E-01 | -1.7145155E-01 | 7.6347011E-02 | -1.7755555E-02 | 1.6062881E-03 |
| 14 | -0.986611 | -2.0001261E-01 | 8.0573244E-02 | -1.894732E-02 | -3.2169422E-03 | 2.5709781E-03 | -4.5243008E-04 | 2.6157207E-05 |
| 15 | -2.48599 | -4.7216252E-02 | 1.6903702E-02 | -2.7894334E-03 | -1.6871224E-04 | 1.2503161E-04 | -1.7285847E-05 | 8.2712986E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.62 | mm | 0.00648 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.52 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.51 | mm | 0.0441 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -108.54 | mm | 0.868 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.22 | mm | 0.0178 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
