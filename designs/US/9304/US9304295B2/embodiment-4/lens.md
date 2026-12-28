# Miniature camera lens, 6 elements, 5.44 mm, f/2.05

- lens: US9304295B2/embodiment-4
- source: US9304295B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.44
- f_number: 2.05
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.44 mm at f/2.05, with a half field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.165 | air | stop |
| 2 | 3.596 | 0.39 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.988 | 0.165 | air | asphere |
| 4 | 2.023 | 0.571 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.91 | 0.275 | air | asphere |
| 6 | 6.285 | 0.934 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.132 | 0.43 | air | asphere |
| 8 | -1.755 | 0.916 | 1.65 / 21.4 | element 4, asphere |
| 9 | -4.24 | 0.192 | air | asphere |
| 10 | 9.557 | 0.618 | 1.544 / 55.9 | element 5, asphere |
| 11 | 33.522 | 0.071 | air | asphere |
| 12 | 2.262 | 1.335 | 1.535 / 56.3 | element 6, asphere |
| 13 | 2.226 | 0.85 | air | asphere |
| 14 | infinity | 0.34 | 1.517 / 64.2 |  |
| 15 | infinity | 0.826 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -18.79 | 1.8594E-02 | 2.4426E-03 | -1.2596E-02 | 6.3156E-03 | -1.5021E-03 | 0 | 0 |
| 3 | -9.7492 | -7.946E-02 | 7.8694E-02 | -6.001E-02 | 2.0827E-02 | -3.1728E-03 | 0 | 0 |
| 4 | -0.47761 | -1.1066E-01 | 6.5531E-02 | -4.2564E-02 | 1.4658E-02 | -3.612E-03 | 4.1562E-04 | 0 |
| 5 | 1.362 | -5.3175E-02 | -1.6776E-05 | 5.1202E-03 | -6.5293E-03 | 1.8418E-03 | -1.8454E-04 | 0 |
| 6 | 2.9695 | -3.302E-02 | -6.1653E-03 | 2.3989E-03 | -3.0019E-04 | -5.7843E-04 | 1.5919E-04 | 0 |
| 7 | -1.3516 | -3.1695E-02 | -5.2363E-03 | 3.4703E-03 | -9.2183E-04 | -1.5279E-05 | 3.5184E-05 | 0 |
| 8 | -1.6816 | -1.9163E-02 | 4.0925E-03 | 1.0093E-02 | -6.9354E-03 | 1.7947E-03 | -1.6142E-04 | 0 |
| 9 | -2.6172 | -3.8805E-02 | 2.288E-02 | -5.7183E-03 | 8.8037E-04 | -1.0653E-04 | 9.8605E-06 | 0 |
| 10 | 2.4449 | 1.9349E-02 | -1.297E-02 | 2.7589E-03 | -3.2392E-04 | -1.1633E-05 | 3.8872E-06 | 0 |
| 11 | 3 | 4.5896E-02 | -2.4466E-02 | 7.3173E-03 | -1.4588E-03 | 1.7717E-04 | -1.1546E-05 | 3.0756E-07 |
| 12 | -3.9747 | -2.5493E-02 | 1.3794E-03 | 4.0378E-04 | -8.4672E-05 | 6.8141E-06 | -2.1535E-07 | 4.8534E-10 |
| 13 | -1.1249 | -4.3561E-02 | 7.3996E-03 | -1.0572E-03 | 1.0855E-04 | -7.1199E-06 | 2.6111E-07 | -4.0631E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.44 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -41.97 | mm | 0.336 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.94 | mm | 0.0795 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.73 | mm | 0.0378 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 24.35 | mm | 0.195 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.91 | mm | 0.175 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
