# Miniature camera lens, 5 elements, 7.79 mm, f/2.7

- lens: US9864171B2/embodiment-6
- source: US9864171B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.79
- f_number: 2.7
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 7.79 mm at f/2.7, with a half field of 15.5 degrees.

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
- Half field: 15.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.848 | 1.7 | 1.544 / 55.9 | element 1, asphere |
| 2 | 47.344 | 0.05 | air | asphere |
| 3 | infinity | 0.077 | air | stop |
| 4 | 21.69 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.245 | 0.224 | air | asphere |
| 6 | 6.29 | 0.888 | 1.64 / 23.3 | element 3, asphere |
| 7 | 6.039 | 1.042 | air | asphere |
| 8 | -57.71 | 0.536 | 1.535 / 55.7 | element 4, asphere |
| 9 | 4.001 | 0.086 | air | asphere |
| 10 | 93.14 | 0.956 | 1.64 / 23.3 | element 5, asphere |
| 11 | -5.521 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.24146 | 2.9937E-03 | 1.4992E-03 | 8.2004E-04 | -6.5435E-04 | 2.8093E-04 | 0 | 0 |
| 2 | -90 | -9.0799E-02 | 2.2405E-01 | -2.25E-01 | 1.0826E-01 | -1.1133E-02 | -6.6059E-03 | 0 |
| 4 | -78 | -2.983E-01 | 9.073E-01 | -1.2837E+00 | 9.8686E-01 | -3.7286E-01 | 4.081E-02 | 0 |
| 5 | -0.3739 | -2.7909E-01 | 9.4671E-01 | -1.4E+00 | 1.2547E+00 | -4.6116E-01 | 0 | 0 |
| 6 | 7.7944 | -9.5551E-02 | 3.6129E-02 | 2.7223E-01 | -5.8578E-01 | 6.0909E-01 | -2.3486E-01 | 0 |
| 7 | 26.069 | -5.4255E-02 | 1.1154E-02 | 3.5788E-02 | -9.48E-02 | 1.1686E-01 | -5.2786E-02 | 0 |
| 8 | -90 | -1.0887E-01 | -5.4726E-02 | 5.9165E-02 | -5.1957E-03 | -6.2636E-04 | 5.1144E-04 | -6.9635E-04 |
| 9 | 1.8289 | -1.4298E-01 | 1.0078E-02 | 4.3012E-02 | -2.9793E-02 | 1.0213E-02 | -1.6152E-03 | 5.0078E-05 |
| 10 | 7.2707 | -7.7586E-02 | 9.7319E-02 | -4.8458E-02 | 1.3016E-02 | -2.0309E-03 | 2.2674E-04 | -2.6673E-05 |
| 11 | -49.609 | -7.1698E-02 | 5.8372E-02 | -2.1181E-02 | 3.859E-03 | -2.8851E-04 | -9.8483E-06 | 1.3597E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.79 | mm | 0.0312 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.49 | mm | 0.0279 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.93 | mm | 0.0314 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 618.68 | mm | 4.95 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.18 | mm | 0.0654 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
