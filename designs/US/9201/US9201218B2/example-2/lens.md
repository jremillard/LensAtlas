# Miniature camera lens, 5 elements, 4.42 mm

- lens: US9201218B2/example-2
- source: US9201218B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.42
- f_number: 2.76
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.42 mm.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.3676 | 0.53 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 6.7342 | 0.12 | air | asphere |
| 4 | -17.4646 | 0.43 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 13.9976 | 0.52 | air | asphere |
| 6 | 19.9486 | 0.49 | 1.53391 / 55.89 | element 3, asphere |
| 7 | 10.1791 | 0.45 | air | asphere |
| 8 | 33.6301 | 0.61 | 1.63351 / 23.63 | element 4, asphere |
| 9 | 7.115 | 0.12 | air | asphere |
| 10 | 1.8921 | 0.49 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 1.2625 | 0.49 | air | asphere |
| 12 | infinity | 0.14 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -15.781042 | -1.1634549E-01 | 1.5238075E+00 | -1.7620241E+00 | -7.0534603E+00 | 3.2515472E+01 | -5.5968799E+01 | 5.2393865E+01 |
| 3 | -82.815583 | -7.7590865E-02 | 4.5727321E-01 | -1.6146745E+00 | 4.5289264E-01 | 5.411768E+00 | 1.253011E+00 | -3.8954857E+01 |
| 4 | -59.321446 | 8.2667075E-02 | -5.8012813E-01 | 1.1884436E+00 | -3.4685795E-01 | -2.188029E+00 | -6.2107966E-01 | 1.1230891E+01 |
| 5 | -58.565895 | 3.6328172E-02 | -1.1259771E-01 | 2.7600713E-01 | -2.9158933E-01 | 1.1612069E+00 | -1.6606693E+00 | -2.0603835E+00 |
| 6 | -31.706279 | 2.7864078E-03 | -3.8997717E-02 | -3.4579209E-01 | 5.5918355E-01 | -3.0418895E-01 | 2.7233069E-01 | -2.7180815E-01 |
| 7 | -22.55318 | 4.393581E-02 | -3.6310448E-01 | 7.4639183E-01 | -8.0766045E-01 | -1.2738526E+00 | 4.5297906E+00 | -4.5548596E+00 |
| 8 | -21.47035 | 1.1247439E-01 | -5.4117797E-01 | 1.3945048E+00 | -2.406174E+00 | 2.1559181E+00 | -1.3640853E+00 | 1.0722859E+00 |
| 9 | 4.9193024 | -6.520341E-02 | 1.0819713E-01 | -5.790677E-01 | 1.4051863E+00 | -2.1859348E+00 | 1.9877857E+00 | -9.9405734E-01 |
| 10 | -11.867386 | -6.1153087E-02 | -3.5376775E-01 | 1.8370931E-01 | 7.8341392E-02 | 1.3174842E-01 | -3.305003E-01 | 1.7297712E-01 |
| 11 | -7.2597679 | 5.1949213E-02 | -5.7257869E-01 | 9.5566554E-01 | -1.0415887E+00 | 7.8589257E-01 | -3.6018993E-01 | 9.716537E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | -8.6655097E+01 | 2.3385806E+02 | -3.6262118E+02 | 3.3834281E+02 | -2.6523655E+02 | 1.8512858E+02 | -6.4809852E+01 |
| 3 | 4.2526874E+01 | 5.0610809E+01 | -1.0333322E+02 | 8.7042123E+00 | 6.3759061E+01 | -2.6007955E+01 | -3.5838575E+00 |
| 4 | -1.2384158E+01 | -4.7429424E+00 | 2.0518819E+01 | -2.2483798E+01 | 1.8623386E+01 | -1.1173869E+01 | 2.8806833E+00 |
| 5 | 6.460598E+00 | -1.6970361E-01 | -6.8076913E+00 | -1.2550737E+00 | 7.1573807E+00 | -5.026125E-01 | -2.0234852E+00 |
| 6 | -1.1634981E+00 | 1.5954013E+00 | 9.1183973E-01 | -1.8832308E+00 | -1.1423269E-02 | 8.6132506E-01 | -2.9630266E-01 |
| 7 | 1.2943236E+00 | 3.7534718E-01 | 3.4290301E-01 | -6.1655721E-01 | 1.4208489E-01 | 6.0237036E-02 | -2.1131694E-02 |
| 8 | -6.9198024E-01 | 6.9927847E-02 | 3.1701971E-02 | 1.767878E-01 | -1.6140971E-01 | 4.7374546E-02 | -4.2790562E-03 |
| 9 | 2.2094601E-01 | -2.3816021E-02 | 5.4716074E-02 | -5.192778E-02 | 2.0984764E-02 | -4.1376161E-03 | 3.3301456E-04 |
| 10 | 2.8720512E-03 | -1.8615776E-02 | -3.4233469E-03 | 4.0015076E-03 | -4.2756864E-04 | -1.4600344E-04 | 2.5791402E-05 |
| 11 | -3.9956159E-02 | 3.2119018E-02 | -1.4853474E-02 | 3.1066876E-03 | -1.4931643E-04 | -3.8123457E-05 | 4.035842E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.42 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.87 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
