# Miniature camera lens, 6 elements, 3.927 mm, f/1.9

- lens: US11061205B2/embodiment-3
- source: US11061205B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.927
- f_number: 1.9
- half_field_deg: 41.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.927 mm at f/1.9, with a half field of
41.8 degrees.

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
- Half field: 41.805 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.179 | air | stop in the patent, stop |
| 2 | 2.415 | 0.391 | 1.459 / 35.598 | 1 in the patent, element 1, asphere |
| 3 | 2.786 | 0.07 | air | 2 in the patent, asphere |
| 4 | 4.189 | 0.456 | 1.68 / 48.561 | 3 in the patent, element 2, asphere |
| 5 | 30.97 | 0.044 | air | 4 in the patent, asphere |
| 6 | 6.295 | 0.65 | 1.707 / 20.461 | 5 in the patent, element 3, asphere |
| 7 | 3.091 | 0.204 | air | 6 in the patent, asphere |
| 8 | 7.621 | 0.35 | 1.693 / 70.015 | 7 in the patent, element 4, asphere |
| 9 | -11.232 | 0.471 | air | 8 in the patent, asphere |
| 10 | -3.67 | 0.267 | 1.702 / 40.028 | 9 in the patent, element 5, asphere |
| 11 | -7.675 | 0.282 | air | 10 in the patent, asphere |
| 12 | 1.199 | 0.785 | 1.615 / 39.971 | 11 in the patent, element 6, asphere |
| 13 | 1.246 | 0.667 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.517 / 64.167 | 13 in the patent |
| 15 | infinity | 0.663 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.31902 | -1.5896751E-02 | 3.828901E-03 | -1.4408759E-02 | 1.3543529E-02 | -1.0259923E-02 | 3.735346E-03 | -1.102772E-03 |
| 3 | 3.2617 | -2.4983959E-02 | -4.6704887E-02 | 3.9447921E-02 | 5.838062E-03 | -1.3925007E-02 | 2.524789E-03 | -2.355692E-03 |
| 4 | 7.5205 | 2.3960399E-02 | -3.690794E-02 | 3.400067E-03 | 4.2630364E-02 | -2.4139721E-02 | -9.28331E-04 | -1.6503E-05 |
| 5 | -2364.2 | -2.0051392E-02 | 2.3590107E-02 | -1.1882427E-01 | 7.7000858E-02 | 1.4927634E-02 | -1.5112994E-02 | -6.1741E-05 |
| 6 | 19.61 | -1.0004512E-01 | 5.405033E-03 | -4.0118726E-02 | -3.3158486E-02 | 8.6630665E-02 | -3.0945003E-02 | 5.21193E-04 |
| 7 | -17.127 | -5.471054E-03 | 3.4988149E-02 | -1.3979597E-01 | 1.9353905E-01 | -1.2982521E-01 | 3.2124035E-02 | -4.44628E-04 |
| 8 | -44.057 | -2.3008686E-02 | -4.963476E-03 | 6.863315E-02 | -6.1349287E-02 | -2.936645E-03 | 2.6453272E-02 | -1.0693382E-02 |
| 9 | 52.064 | -1.6371054E-02 | -7.4397929E-02 | 1.2766657E-01 | -9.7341283E-02 | 4.1618524E-02 | -7.348737E-03 | -2.06263E-04 |
| 10 | -25.576 | 1.0604876E-01 | -2.9134818E-01 | 3.9391704E-01 | -4.3851139E-01 | 3.0486485E-01 | -1.1615368E-01 | 1.7964381E-02 |
| 11 | 10.635 | -1.1926273E-01 | 2.0813538E-01 | -2.6234632E-01 | 1.7470821E-01 | -6.5141812E-02 | 1.27E-02 | -9.74E-04 |
| 12 | -6.5457 | -1.1926273E-01 | 2.9241566E-02 | -3.488113E-03 | 3.8952E-05 | 4.57E-05 | 2.58E-06 | -1.05E-06 |
| 13 | -6.1773 | -1.2643371E-01 | 1.7939861E-02 | -2.739229E-03 | 1.78312E-04 | 2.23E-06 | -7.39E-07 | 1.51E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.927 | mm | 0.0157 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.805 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 2.23358): the printed height is that without distortion.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
