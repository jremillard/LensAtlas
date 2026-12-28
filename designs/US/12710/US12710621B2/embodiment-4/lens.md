# Miniature camera lens, 4 elements, 2.01 mm, f/2.35

- lens: US12710621B2/embodiment-4
- source: US12710621B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.01
- f_number: 2.35
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photography optical lens
assembly, image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces.
The focal length is 2.01 mm at f/2.35, with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.131 | air | stop |
| 2 | 0.7611 | 0.288 | 1.534 / 56 | element 1, asphere |
| 3 | 2.017 | 0.069 | air | asphere |
| 4 | infinity | 0.101 | air |  |
| 5 | -2.6661 | 0.168 | 1.669 / 19.5 | element 2, asphere |
| 6 | -7.6322 | 0.1 | air | asphere |
| 7 | -1.8767 | 0.254 | 1.544 / 56 | element 3, asphere |
| 8 | -0.8468 | 0.216 | air | asphere |
| 9 | infinity | 0.526 | air |  |
| 10 | 3.2141 | 0.221 | 1.534 / 56 | element 4, asphere |
| 11 | 0.7456 | 0.379 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0498793 | -2.40149305E-01 | 1.34812621E+01 | -2.78076513E+02 | 3.24402429E+03 | -2.15175434E+04 | 7.75334908E+04 | -1.28613118E+05 |
| 3 | -1.52952 | -3.35142683E-01 | 1.72635617E+01 | -6.02286443E+02 | 1.13087544E+04 | -1.27213268E+05 | 8.32034977E+05 | -2.92502444E+06 |
| 5 | 6.15286 | -1.89841574E+00 | 5.2556544E+01 | -2.40097866E+03 | 6.72057094E+04 | -1.20365901E+06 | 1.39057417E+07 | -1.02894663E+08 |
| 6 | 99 | -5.74195367E-01 | -1.15450026E+01 | 4.88227497E+02 | -1.14822995E+04 | 1.71469818E+05 | -1.68034466E+06 | 1.09382931E+07 |
| 7 | 2.28824 | -2.33838042E-02 | -1.00070618E+01 | 2.82119912E+02 | -4.40267807E+03 | 4.49313251E+04 | -3.02736938E+05 | 1.36737509E+06 |
| 8 | -0.892379 | -4.88132452E-01 | 1.16653946E+01 | -1.81547483E+02 | 1.91899519E+03 | -1.33601598E+04 | 6.41732225E+04 | -2.14478832E+05 |
| 10 | -16.6073 | -2.11446143E+00 | 5.26233344E+00 | -9.74753343E+00 | 1.28238332E+01 | -1.01807519E+01 | 3.39183745E+00 | 1.58118526E+00 |
| 11 | -1.01245 | -2.39016521E+00 | 6.7772475E+00 | -1.59734424E+01 | 2.87349736E+01 | -3.84654574E+01 | 3.78436829E+01 | -2.71775392E+01 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 2 | 4.92198445E+04 | 0 | 0 | 0 | 0 | 0 |
| 3 | 4.25337229E+06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 4.69880171E+08 | -1.20343143E+09 | 1.31976243E+09 | 0 | 0 | 0 |
| 6 | -4.67084579E+07 | 1.25305801E+08 | -1.90797758E+08 | 1.25262683E+08 | 0 | 0 |
| 7 | -4.1167626E+06 | 7.92032174E+06 | -8.77667143E+06 | 4.24143384E+06 | 0 | 0 |
| 8 | 5.06879012E+05 | -8.79908782E+05 | 1.17123728E+06 | -1.18146023E+06 | 7.89816497E+05 | -2.4914809E+05 |
| 10 | -2.39616769E+00 | 1.26128733E+00 | -3.60722211E-01 | 5.56180502E-02 | -3.63240806E-03 | 0 |
| 11 | 1.41353144E+01 | -5.24511947E+00 | 1.3493586E+00 | -2.28105916E-01 | 2.27420831E-02 | -1.01151344E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.01 | mm | 0.00804 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.21 | mm | 0.0497 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.61 | mm | 0.0209 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.88 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
