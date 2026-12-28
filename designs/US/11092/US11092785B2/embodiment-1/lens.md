# Miniature camera lens, 5 elements, 3.78 mm, f/2.05

- lens: US11092785B2/embodiment-1
- source: US11092785B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.78
- f_number: 2.05
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−−+−, +−0+−, +−++−, +−+−−, or +−−−− refractive powers, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.78 mm
at f/2.05, with a half field of 40.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.334 | air | stop |
| 2 | 1.34 | 0.614 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.268 | 0.12 | air | asphere |
| 4 | -196.464 | 0.204 | 1.679 / 18.4 | element 2, asphere |
| 5 | 5.738 | 0.157 | air | asphere |
| 6 | infinity | 0.149 | air |  |
| 7 | -167.224 | 0.352 | 1.582 / 30.2 | element 3, asphere |
| 8 | 191.205 | 0.427 | air | asphere |
| 9 | 4.512 | 0.369 | 1.582 / 30.2 | element 4, asphere |
| 10 | 12.119 | 0.377 | air | asphere |
| 11 | 3.41 | 0.662 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.489 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.362 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.13988 | -2.9077E-02 | 8.3565E-02 | -3.5761E-01 | 6.4464E-01 | -7.1245E-01 | 3.7765E-01 | -1.0206E-01 |
| 3 | 17.949 | -1.0958E-01 | -2.1733E-02 | 3.0522E-01 | -8.2937E-01 | 1.0199E+00 | -6.7681E-01 | 1.8393E-01 |
| 4 | -99 | -1.1837E-01 | 4.7618E-01 | -6.9703E-01 | 1.4291E+00 | -2.482E+00 | 2.4631E+00 | -9.7355E-01 |
| 5 | -22.521 | -2.5667E-02 | 3.9412E-01 | -1.059E-01 | 1.2626E-01 | -1.138E+00 | 2.4809E+00 | -1.3312E+00 |
| 7 | 99 | -2.8945E-01 | 1.2388E-01 | 3.1464E-01 | -2.5726E+00 | 6.6606E+00 | -8.0519E+00 | 3.9794E+00 |
| 8 | 99 | -2.9003E-01 | 3.9331E-01 | -1.8587E+00 | 6.3382E+00 | -1.4016E+01 | 1.9751E+01 | -1.7002E+01 |
| 9 | -22.087 | -7.7667E-02 | 9.1403E-02 | -3.6326E-01 | 3.9796E-01 | -2.0185E-01 | -4.8727E-02 | 1.1361E-01 |
| 10 | -94.784 | -1.4336E-01 | 3.0092E-01 | -5.5556E-01 | 5.8792E-01 | -4.1929E-01 | 2.0098E-01 | -5.9672E-02 |
| 11 | -1.7046 | -4.0706E-01 | 2.7808E-01 | -1.5135E-01 | 7.1785E-02 | -2.4338E-02 | 5.3122E-03 | -7.0655E-04 |
| 12 | -1.0421 | -3.2854E-01 | 2.2151E-01 | -1.2256E-01 | 4.7556E-02 | -1.2193E-02 | 1.9858E-03 | -1.9506E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 8.17E+00 | -1.6716E+00 |
| 9 | -4.7906E-02 | 6.5132E-03 |
| 10 | 9.7184E-03 | -6.5945E-04 |
| 11 | 5.2196E-05 | -1.6454E-06 |
| 12 | 1.0454E-05 | -2.3352E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.2 | mm | 0.0656 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -153.1 | mm | 1.22 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.12 | mm | 0.097 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.63 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
