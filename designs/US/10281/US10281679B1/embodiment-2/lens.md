# Miniature camera lens, 7 elements, 3.88 mm, f/2.18

- lens: US10281679B1/embodiment-2
- source: US10281679B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.18
- half_field_deg: 37.41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.88 mm at f/2.18, with a half field of
37.41 degrees.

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
- Half field: 37.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air | stop in the patent, stop |
| 2 | 35.3 | 0.22 | 1.6613 / 20.37 | 1 in the patent, element 1, asphere |
| 3 | 9.445 | 0.025 | air | 2 in the patent, asphere |
| 4 | 2.175 | 0.451 | 1.755 / 51.16 | 3 in the patent, element 2, asphere |
| 5 | 12.181 | 0.48 | air | 4 in the patent, asphere |
| 6 | 16.986 | 0.21 | 1.6355 / 23.97 | 5 in the patent, element 3, asphere |
| 7 | 6.07 | 0.134 | air | 6 in the patent, asphere |
| 8 | -10.41 | 0.326 | 1.6613 / 20.37 | 7 in the patent, element 4, asphere |
| 9 | -10.65 | 0.439 | air | 8 in the patent, asphere |
| 10 | -2.52 | 0.813 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.089 | 0.03 | air | 10 in the patent, asphere |
| 12 | 7.263 | 0.606 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 4.977 | 0.05 | air | 12 in the patent, asphere |
| 14 | 3.032 | 0.32 | 1.6713 / 19.24 | 13 in the patent, element 7, asphere |
| 15 | 1.257 | 0.694 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.2567E-02 | -3.2913E-03 | -2.9758E-03 | -6.1208E-02 | 6.1389E-02 | 1.1255E-02 | -2.5546E-02 |
| 3 | -112.94 | 4.8583E-02 | -7.4831E-02 | 1.6925E-02 | -2.4518E-02 | -3.9911E-02 | 1.1852E-01 | -6.7166E-02 |
| 4 | 1.1003 | 3.5539E-02 | -5.2028E-02 | 8.8047E-02 | -4.7042E-02 | -6.0522E-02 | 1.3279E-01 | -5.6166E-02 |
| 5 | 99.789 | -3.656E-02 | 6.2207E-02 | -7.917E-02 | 1.7639E-01 | -3.4562E-02 | -1.7747E-01 | 1.4937E-01 |
| 6 | 0 | -1.1116E-01 | -4.6147E-02 | 6.1306E-02 | -6.0566E-03 | 7.2745E-03 | 0 | 0 |
| 7 | 0 | -1.9852E-02 | 1.762E-03 | 1.8847E-02 | -4.121E-03 | -7.7691E-03 | 0 | 0 |
| 8 | 2.4063 | -2.2508E-02 | 5.5296E-02 | 6.4206E-03 | -1.9754E-02 | 2.9359E-03 | 5.4633E-03 | -5.0917E-03 |
| 9 | 4.0841 | -5.8812E-02 | 3.8397E-02 | -7.66E-03 | 1.0557E-02 | 1.8759E-03 | -4.8595E-04 | -3.5548E-04 |
| 10 | -0.21217 | 1.2729E-02 | 1.8515E-02 | 5.6061E-04 | -1.8717E-03 | -4.4259E-04 | 1.8287E-04 | -8.5678E-07 |
| 11 | -3.2367 | -5.5467E-02 | 3.8403E-02 | -5.5927E-03 | -4.6419E-04 | -3.4163E-05 | -9.4757E-06 | -3.5867E-07 |
| 12 | -0.10563 | -7.9711E-03 | -1.1205E-03 | -2.6719E-04 | -5.513E-05 | -9.234E-06 | 2.9463E-06 | 3.8682E-07 |
| 13 | -1.4938 | -1.5106E-02 | -2.6377E-03 | 2.086E-04 | -8.3852E-05 | 2.0958E-06 | 1.0143E-06 | 3.9581E-08 |
| 14 | -4.812 | -3.7865E-02 | 4.1502E-03 | -2.6426E-04 | 1.3258E-05 | 2.9379E-06 | -2.7292E-07 | -4.6045E-08 |
| 15 | -5.6835 | -2.5646E-02 | 3.3039E-03 | -9.3285E-06 | -2.0953E-05 | -3.9943E-07 | 6.1834E-08 | 5.7667E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.395 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.428 | mm | 0.0274 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.864 | mm | 0.119 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1513.58 | mm | 12.1 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -32.448 | mm | 0.26 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.416 | mm | 0.0273 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.41 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -19.5662), `f_element7` (calculated -3.44822):
  printed value is about 1% short of the value from the table's d-line index (high-dispersion
  element, probably another wavelength).
