# Camera lens, 5 elements, 11.662 mm, f/2.89

- lens: US11243378B2/embodiment-2
- source: US11243378B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.662
- f_number: 2.89
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 11.662 mm at f/2.89, with a half field of 14
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.795563 | 1.894214 | 1.6855 / 54.62 | element 1, asphere |
| 2 | 11.10133 | 1.306691 | air | asphere |
| 3 | infinity | 0.2941134 | air | stop |
| 4 | -2.96902 | 0.3082121 | 1.6606 / 20.401 | element 2, asphere |
| 5 | 5.077025 | 0.0618987 | air | asphere |
| 6 | 3.483001 | 0.736 | 1.5352 / 56.115 | element 3, asphere |
| 7 | 31.74468 | 0.2892055 | air | asphere |
| 8 | 4.129894 | 1.115346 | 1.6606 / 20.401 | element 4, asphere |
| 9 | -11.4799 | 0.5321955 | air | asphere |
| 10 | -26.4462 | 0.316 | 1.5352 / 56.115 | element 5, asphere |
| 11 | 6.738203 | 0.7317082 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.167 |  |
| 13 | infinity | 4.015623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.087906 | -5.932923E-04 | -8.376321E-05 | -2.183594E-05 | 3.478742E-06 | -3.715681E-07 | -3.097985E-07 | 3.592434E-08 |
| 2 | 0 | -1.968761E-03 | -2.388753E-04 | -1.423138E-04 | -1.208229E-05 | 9.620461E-06 | 1.158765E-06 | -8.192047E-07 |
| 4 | 0 | 2.221491E-02 | -2.71363E-03 | -1.276931E-03 | 2.823248E-04 | 2.135183E-04 | 9.197136E-05 | -9.038807E-05 |
| 5 | 0.399185 | -1.907606E-03 | -4.914287E-03 | 5.424817E-04 | 6.885047E-04 | 5.083022E-04 | 2.411018E-05 | -1.865735E-04 |
| 6 | -1.167994 | -4.135665E-03 | -4.430479E-03 | 1.77357E-03 | 7.389976E-04 | 3.951327E-04 | -2.502599E-05 | -1.404232E-04 |
| 7 | -111.241 | -6.860344E-04 | 5.026676E-03 | 9.375325E-04 | -4.949733E-04 | 3.101938E-04 | 7.492518E-05 | -7.801564E-05 |
| 8 | -6.467702 | -8.823053E-03 | 3.239419E-03 | 9.125238E-04 | 6.698116E-05 | -8.18263E-05 | -1.058685E-05 | 5.312683E-06 |
| 9 | -106.4059 | -7.890729E-03 | 1.442625E-03 | 7.466141E-04 | 1.997526E-04 | -4.135951E-05 | 5.944844E-06 | 8.737307E-07 |
| 10 | -154.9735 | -1.703669E-02 | 2.8089E-03 | 5.424852E-04 | -8.174098E-05 | 8.185805E-05 | 6.025003E-06 | -5.965039E-06 |
| 11 | -22.57639 | -1.018989E-02 | 2.776264E-03 | -7.115205E-04 | 1.963699E-04 | 1.966614E-05 | -4.775077E-06 | -9.53261E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.662 | mm | 0.0466 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.793 | mm | 0.0223 | printed | lens table of Embodiment 2 in text.md |
| f_element5 | focal length of element 5 in air |  | -10 | mm | 0.08 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power |  | 5.047 | mm | 0.0202 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
