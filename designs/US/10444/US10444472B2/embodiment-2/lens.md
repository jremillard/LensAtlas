# Miniature camera lens, 7 elements, 3.866 mm, f/2.15

- lens: US10444472B2/embodiment-2
- source: US10444472B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.866
- f_number: 2.15
- half_field_deg: 37.39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.866 mm at f/2.15, with a half field of
37.39 degrees.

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
- Half field: 37.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.692 | 0.205 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.217 | 0.061 | air | 2 in the patent, asphere |
| 4 | 1.906 | 0.584 | 1.7725 / 49.46 | 3 in the patent, element 2, asphere |
| 5 | 10.349 | 0.157 | air | 4 in the patent, asphere |
| 6 | -2464.695 | 0.41 | 1.5346 / 56.07 | 5 in the patent, element 3, asphere |
| 7 | -8.125 | 0.692 | air | 6 in the patent, asphere |
| 8 | -5.709 | 0.28 | 1.6613 / 20.37 | 7 in the patent, element 4, asphere |
| 9 | 139.61 | 0.195 | air | 8 in the patent, asphere |
| 10 | -5.203 | 0.573 | 1.7725 / 49.46 | 9 in the patent, element 5, asphere |
| 11 | -1.266 | 0.03 | air | 10 in the patent, asphere |
| 12 | -8.758 | 0.416 | 1.5346 / 56.07 | 11 in the patent, element 6, asphere |
| 13 | 3.495 | 0.03 | air | 12 in the patent, asphere |
| 14 | 2.404 | 0.3 | 1.5352 / 56.12 | 13 in the patent, element 7, asphere |
| 15 | 1.166 | 0.61 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.306 | -4.0708E-02 | 4.2742E-02 | -4.3729E-02 | -2.9456E-02 | 6.1965E-02 | -2.4875E-02 | 9.1326E-04 |
| 3 | -4.5414 | -6.0467E-03 | -2.6436E-02 | 2.5735E-02 | -1.1461E-02 | -1.5174E-02 | 2.5774E-02 | -7.7889E-03 |
| 4 | -0.82312 | -6.7115E-02 | 5.2284E-02 | -1.0347E-02 | 1.0338E-03 | 4.7356E-03 | -2.1381E-03 | -9.6001E-04 |
| 5 | 0 | -2.5627E-02 | 2.2966E-02 | -2.599E-02 | 1.5179E-02 | 3.0519E-04 | -3.5291E-04 | -3.9822E-03 |
| 6 | 0 | -1.5368E-02 | -2.5703E-02 | 8.9018E-03 | -2.3538E-02 | 2.1402E-03 | 1.0067E-04 | 2.4977E-03 |
| 7 | 10.173 | -1.1874E-02 | -1.8139E-02 | -1.1301E-02 | -1.3591E-03 | -2.8441E-03 | -4.4814E-04 | 2.8261E-03 |
| 8 | 0 | -1.1925E-01 | 3.3675E-03 | -7.0608E-03 | 7.9517E-03 | -9.2953E-03 | -2.1034E-03 | 1.4109E-03 |
| 9 | 0 | -1.081E-01 | 2.0498E-02 | -5.8235E-04 | -3.0705E-04 | -7.7087E-04 | 8.0627E-05 | 1.7247E-04 |
| 10 | 5.8916 | -2.6237E-03 | 1.8955E-02 | -2.5404E-03 | -3.6387E-04 | -4.822E-04 | 3.4487E-04 | -3.8033E-05 |
| 11 | -4.4009 | -4.755E-02 | 3.635E-02 | -3.6163E-03 | -7.4391E-04 | -1.011E-04 | 9.0331E-05 | 8.3437E-06 |
| 12 | 0 | -2.2818E-02 | 2.4974E-03 | -7.1036E-04 | 9.861E-06 | -5.298E-06 | 2.2342E-05 | 6.7042E-07 |
| 13 | -22.033 | -1.8244E-02 | -4.6021E-03 | 6.4137E-04 | 1.568E-05 | 2.5079E-06 | -1.4887E-06 | 2.4105E-07 |
| 14 | -5.1554 | -3.5593E-02 | 8.1457E-04 | 3.1553E-04 | 1.7894E-05 | 2.5383E-07 | -6.106E-07 | 1.2358E-08 |
| 15 | -5.438 | -3.2337E-02 | 4.9549E-03 | -4.0846E-04 | 7.0492E-06 | 6.6311E-07 | -1.5294E-08 | -1.0343E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.866 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.74 | mm | 0.0619 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.926 | mm | 0.0234 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.198 | mm | 0.122 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.215 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.029 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.603 | mm | 0.0368 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.603 | mm | 0.0368 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.39 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element1` (calculated -7.81194), `f_element4` (calculated -8.28748): the
  high-dispersion element comes out about 1% stronger than printed, as if the patent computed it at
  another wavelength (about 555 nm) than the d-line index.
