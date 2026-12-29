# Camera lens, 6 elements, 4.52 mm

- lens: US9453988B2/example-19
- source: US9453988B2
- example: Example 19, TABLE-US-00019 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 1.6
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 7 aspheric surfaces. The focal length is 4.52 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.8269 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.5076 | 3.29083 | air |  |
| 3 | 10.3982 | 3.2 | 1.83481 / 42.7 | element 2 |
| 4 | -7.4325 | -0.1 | air |  |
| 5 | infinity | 1.41204 | air | stop |
| 6 | -46.42232 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 4.2133 | 0.5 | air | asphere |
| 8 | 12.9394 | 2.1 | 1.53114 / 55.4 | element 4, asphere |
| 9 | -4.3026 | 0.18001 | air | asphere |
| 10 | 6.8639 | 2.3 | 1.53114 / 55.4 | element 5, asphere |
| 11 | -17.1785 | 0.8 | air | asphere |
| 12 | -6.9401 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.78096 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 4.2268845E-04 | -2.9049413E-02 | -3.29131E-03 | 7.9843926E-03 | -2.0196475E-03 | 1.428133E-04 | 0 |
| 7 | -1 | -5.7328594E-03 | -1.7099312E-02 | -1.6654641E-02 | 1.8011679E-02 | -5.681526E-03 | 5.2836476E-04 | 7.7273291E-05 |
| 8 | 0 | 0 | 5.018126E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 1.0122333E-02 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 6.1616635E-03 | -8.1441051E-03 | 1.2772099E-02 | -6.6635126E-03 | 1.5385749E-03 | -1.3074054E-04 | 0 |
| 11 | 0 | 1.6664907E-03 | -1.0318695E-02 | 9.0519784E-04 | 2.7390426E-03 | -1.2610988E-03 | 1.8479877E-04 | 0 |
| 12 | -1 | -5.6850954E-03 | 7.0027198E-05 | -4.9227644E-03 | 3.6117474E-03 | -1.286091E-03 | 1.7939766E-04 | 0 |

| surface | A10 |
|---|---|
| 6 | 0 |
| 7 | -1.4400348E-05 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
