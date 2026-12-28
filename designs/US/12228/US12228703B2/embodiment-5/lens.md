# Miniature camera lens, 7 elements, 6.14 mm, f/1.84

- lens: US12228703B2/embodiment-5
- source: US12228703B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.14
- f_number: 1.84
- half_field_deg: 44.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 6.14 mm at f/1.84, with a half field of 44.8 degrees.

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
- Half field: 44.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.71 | air | stop |
| 2 | 2.2782 | 0.797 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.1888 | 0.251 | air | asphere |
| 4 | 12.4682 | 0.279 | 1.686 / 18.4 | element 2, asphere |
| 5 | 8.1536 | 0.215 | air | asphere |
| 6 | infinity | 0.105 | air |  |
| 7 | 63.4242 | 0.52 | 1.544 / 56 | element 3, asphere |
| 8 | -6.3633 | 0.034 | air | asphere |
| 9 | -11.0789 | 0.28 | 1.656 / 21.3 | element 4, asphere |
| 10 | 41.0893 | 0.446 | air | asphere |
| 11 | 13.1045 | 0.359 | 1.686 / 18.4 | element 5, asphere |
| 12 | 16.5203 | -0.179 | air | asphere |
| 13 | infinity | 0.773 | air |  |
| 14 | 3.2076 | 0.579 | 1.587 / 28.3 | element 6, asphere |
| 15 | 5.1617 | 1.54 | air | asphere |
| 16 | -2.0254 | 0.506 | 1.587 / 28.3 | element 7, asphere |
| 17 | -11.2933 | 0.336 | air | asphere |
| 18 | infinity | 0.145 | 1.762 / 26.6 |  |
| 19 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.95254 | 3.646259536E-02 | 1.407180082E-02 | -3.87698163E-02 | 4.95878904E-02 | -3.884187612E-02 | 1.946152675E-02 | -6.093925448E-03 |
| 3 | -1.46903 | -5.756946943E-03 | -1.3113034E-02 | 3.561884901E-02 | -5.65932742E-02 | 5.401604601E-02 | -3.175403252E-02 | 1.129576136E-02 |
| 4 | 0 | -3.203296912E-02 | 2.274130419E-02 | -4.8956246E-02 | 1.125007237E-01 | -1.567928094E-01 | 1.421144845E-01 | -8.35386469E-02 |
| 5 | -24.0279 | -1.459547834E-02 | 8.115968691E-03 | 1.923459335E-02 | -4.273786967E-02 | 6.456378681E-02 | -5.569905449E-02 | 2.73114271E-02 |
| 7 | 0 | 1.638057878E-02 | -1.370239935E-01 | 4.044603986E-01 | -7.502176102E-01 | 8.735456019E-01 | -6.349726992E-01 | 2.788479282E-01 |
| 8 | 3.20483 | 7.090951589E-02 | -2.198624107E-01 | 3.29557105E-01 | -3.968053945E-01 | 3.652173768E-01 | -2.166410328E-01 | 7.557763668E-02 |
| 9 | 0 | 2.778044846E-02 | -1.764883779E-01 | 2.392027866E-01 | -2.622740678E-01 | 2.415760709E-01 | -1.45910435E-01 | 5.109520998E-02 |
| 10 | 0 | -2.787291479E-02 | -4.024859854E-02 | 6.52238149E-02 | -7.106263653E-02 | 5.453523573E-02 | -2.678718231E-02 | 7.780535667E-03 |
| 11 | 0 | -4.656428897E-02 | 2.909534825E-02 | -3.951280212E-03 | -5.085463357E-02 | 9.275725154E-02 | -8.89659803E-02 | 5.330133775E-02 |
| 12 | 8.41695 | -8.309722291E-02 | 7.753942668E-02 | -7.88846852E-02 | 6.410931946E-02 | -3.804129401E-02 | 1.547602236E-02 | -4.204464053E-03 |
| 14 | -27.4502 | 1.537603399E-02 | -4.966017141E-02 | 3.034757881E-02 | -1.190897681E-02 | 3.04883562E-03 | -5.035529565E-04 | 5.329828095E-05 |
| 15 | -0.254341 | -2.688603457E-02 | -7.586943635E-03 | 5.179876477E-03 | -1.863378304E-03 | 5.031860296E-04 | -9.773631634E-05 | 1.316842076E-05 |
| 16 | -1.028 | -6.922545571E-03 | 2.621712745E-02 | -2.403104257E-02 | 1.103763217E-02 | -3.030317808E-03 | 5.485415485E-04 | -6.890352812E-05 |
| 17 | 1.54791 | -4.064241913E-02 | 3.519619048E-02 | -1.658579093E-02 | 4.513208519E-03 | -7.58453961E-04 | 7.980747367E-05 | -4.863752664E-06 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 1.091436695E-03 | -8.62526936E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | -2.23592278E-03 | 1.883641245E-04 | 0 | 0 | 0 | 0 | 0 |
| 4 | 3.048917731E-02 | -6.254484055E-03 | 5.502401916E-04 | 0 | 0 | 0 | 0 |
| 5 | -7.163225386E-03 | 7.887353229E-04 | 0 | 0 | 0 | 0 | 0 |
| 7 | -6.762257813E-02 | 6.935115559E-03 | 0 | 0 | 0 | 0 | 0 |
| 8 | -1.414398595E-02 | 1.098758526E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | -9.393171088E-03 | 7.01477494E-04 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1.192451857E-03 | 7.341665333E-05 | 0 | 0 | 0 | 0 | 0 |
| 11 | -2.080510613E-02 | 5.295280518E-03 | -8.480856591E-04 | 7.759398741E-05 | -3.089861334E-06 | 0 | 0 |
| 12 | 7.540660341E-04 | -8.736782121E-05 | 6.20770084E-06 | -2.403335988E-07 | 3.701887573E-09 | 0 | 0 |
| 14 | -3.478474567E-06 | 1.216483213E-07 | -8.766487725E-10 | -7.791096434E-11 | 1.873951005E-12 | 0 | 0 |
| 15 | -1.212113142E-06 | 7.468734047E-08 | -2.945244743E-09 | 6.718813746E-11 | -6.743089355E-13 | 0 | 0 |
| 16 | 6.160556849E-06 | -3.953040442E-07 | 1.808168335E-08 | -5.754043605E-10 | 1.209957357E-11 | -1.510276121E-13 | 8.465683099E-16 |
| 17 | 9.313310339E-08 | 1.038277439E-08 | -1.024599491E-09 | 4.498548273E-11 | -1.118736231E-12 | 1.524264102E-14 | -8.875014595E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.14 | mm | 0.0246 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.8 | mm | 0.0544 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -35.27 | mm | 0.282 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.66 | mm | 0.0853 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.27 | mm | 0.106 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 88.59 | mm | 0.709 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13 | mm | 0.104 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.29 | mm | 0.0343 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
