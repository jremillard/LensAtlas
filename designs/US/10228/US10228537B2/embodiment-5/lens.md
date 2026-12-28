# Miniature camera lens, 5 elements, 1.729 mm, f/2

- lens: US10228537B2/embodiment-5
- source: US10228537B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.729
- f_number: 2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.729 mm at
f/2, with a half field of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.026 | air | stop |
| 2 | 2.708692518 | 0.299 | 1.544 / 55.96 | element 1, asphere |
| 3 | -1.474238682 | 0 | air | asphere |
| 4 | infinity | 0.025 | air |  |
| 5 | 5.444190462 | 0.175 | 1.642 / 22.46 | element 2, asphere |
| 6 | 1.024711619 | 0.065 | air | asphere |
| 7 | 1.280081916 | 0.186 | 1.642 / 22.46 | element 3, asphere |
| 8 | 2.6270031 | 0.097 | air | asphere |
| 9 | -0.971730002 | 0.4 | 1.544 / 55.96 | element 4, asphere |
| 10 | -0.596299142 | 0.05 | air | asphere |
| 11 | 0.508619357 | 0.176 | 1.584 / 29.88 | element 5, asphere |
| 12 | 0.366217972 | 0.211 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.13 |  |
| 14 | infinity | 0.669 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -32.84979 | 4.820125E-01 | -2.045291E+01 | 3.514838E+02 | -3.530231E+03 | 1.915886E+04 | -5.172143E+04 | 5.131019E+04 |
| 3 | 5.359429 | 2.238068E+00 | -3.837246E+01 | 4.109675E+02 | -3.148632E+03 | 1.519854E+04 | -4.062298E+04 | 4.450824E+04 |
| 5 | -50.45223 | 1.425194E+00 | -2.690386E+01 | 2.900488E+02 | -2.834717E+03 | 1.793957E+04 | -6.165771E+04 | 8.26708E+04 |
| 6 | -5.044855 | -1.416498E+00 | 2.434123E+01 | -2.731889E+02 | 1.690838E+03 | -6.425901E+03 | 1.179687E+04 | -6.87303E+03 |
| 7 | -8.2703 | -1.654469E+00 | 2.64976E+01 | -4.024263E+02 | 3.63832E+03 | -1.856781E+04 | 4.68611E+04 | -4.509548E+04 |
| 8 | 13.12028 | 1.108558E+00 | -2.341422E+01 | 1.911254E+02 | -9.435728E+02 | 2.718236E+03 | -4.068423E+03 | 2.351273E+03 |
| 9 | -1.355578 | 3.605677E+00 | -2.1192E+01 | 2.897087E+01 | 4.223111E+02 | -2.289505E+03 | 4.597387E+03 | -3.433354E+03 |
| 10 | -5.915311 | -1.18507E+00 | -9.424834E-01 | 5.69906E+01 | -4.429835E+02 | 1.604327E+03 | -2.638633E+03 | 1.607592E+03 |
| 11 | -2.04409 | -1.545346E+00 | -4.904282E+00 | 4.396436E+01 | -1.721603E+02 | 3.773337E+02 | -4.2908E+02 | 1.941563E+02 |
| 12 | -1.962765 | -2.603215E+00 | 7.32242E+00 | -1.656193E+01 | 2.593742E+01 | -2.497098E+01 | 1.301351E+01 | -2.840411E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.7294 | mm | 0.00692 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.794 | mm | 0.0144 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.98 | mm | 0.0158 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.657 | mm | 0.0293 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.055 | mm | 0.0164 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.106 | mm | 0.0328 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.5 deg | 1.6 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- For this embodiment the printed k is read as 1 + conic constant: only that reproduces the printed
  inflection-point sags.
- **Doubtful values** `f_element2` (calculated -1.99713), `f_element3` (calculated 3.68964): printed
  focal length is at the 555 nm reference wavelength; the table index is a d-line value.
