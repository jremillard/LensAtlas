# Wide-angle lens, 6 elements, 1.61 mm, f/2.39

- lens: US10317646B2/embodiment-1
- source: US10317646B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.61
- f_number: 2.39
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging module, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.61 mm at f/2.39, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.441 | 0.254 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.052 | 0.247 | air | asphere |
| 3 | 0.854 | 0.349 | 1.545 / 56.1 | element 2, asphere |
| 4 | 1.493 | 0.229 | air | asphere |
| 5 | infinity | 0.008 | air | stop |
| 6 | 7.178 | 0.484 | 1.545 / 56.1 | element 3, asphere |
| 7 | -1.152 | 0.185 | air | asphere |
| 8 | 8.712 | 0.69 | 1.545 / 56.1 | element 4, asphere |
| 9 | -0.984 | 0.115 | air | asphere |
| 10 | -0.478 | 0.27 | 1.66 / 20.4 | element 5, asphere |
| 11 | -0.789 | 0.137 | air | asphere |
| 12 | 1.556 | 0.567 | 1.544 / 56 | element 6, asphere |
| 13 | 1.131 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -72.762 | 1.5042E-01 | -9.5882E-02 | 6.4636E-02 | -2.677E-02 | 5.4752E-03 | 0 | 0 |
| 2 | -0.56621 | -2.8286E-01 | 6.4607E-01 | -1.6175E+00 | 3.526E+00 | -4.5091E+00 | 2.4679E+00 | 0 |
| 3 | -2.5917 | 8.9951E-03 | -5.7625E-01 | 2.1089E+00 | -6.616E+00 | 1.3736E+01 | -1.033E+01 | 0 |
| 4 | -2.7941 | 6.8404E-01 | -4.7337E+00 | 5.14E+01 | -2.315E+02 | 4.771E+02 | 0 | 0 |
| 6 | -90 | -1.4519E-01 | 2.2194E+00 | -2.1146E+01 | 9.285E+01 | -1.4624E+02 | 0 | 0 |
| 7 | -0.44951 | -2.995E-01 | -1.1504E+00 | 5.8215E+00 | -1.9101E+01 | 2.2004E+01 | 0 | 0 |
| 8 | 3 | -1.9155E-01 | 6.292E-02 | -1.1861E+00 | 5.6874E+00 | -1.4291E+01 | 1.163E+01 | 0 |
| 9 | -0.36194 | 3.413E-01 | -2.7653E+00 | 1.0527E+01 | -2.0496E+01 | 1.8455E+01 | -5.9493E+00 | 0 |
| 10 | -1.115 | 1.6283E+00 | -5.7375E+00 | 1.7552E+01 | -3.4943E+01 | 3.5541E+01 | -1.3895E+01 | 0 |
| 11 | -5.5943 | -1.6164E-01 | 1.6865E+00 | -3.5995E+00 | 3.8842E+00 | -2.2813E+00 | 6.9057E-01 | -8.4397E-02 |
| 12 | -5.5582 | -2.1533E-01 | 1.2706E-01 | -9.8292E-02 | 6.3963E-02 | -2.2033E-02 | 3.7004E-03 | -2.4478E-04 |
| 13 | -0.91742 | -3.4056E-01 | 2.0961E-01 | -1.2095E-01 | 5.0206E-02 | -1.3626E-02 | 2.0945E-03 | -1.3495E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.61 | mm | 0.00644 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.64 | mm | 0.0131 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.86 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.66 | mm | 0.0133 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.38 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
