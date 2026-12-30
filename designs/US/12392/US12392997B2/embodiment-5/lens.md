# Miniature camera lens, 6 elements, 3.72 mm, f/2.35

- lens: US12392997B2/embodiment-5
- source: US12392997B2
- example: Embodiment 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.72
- f_number: 2.35
- half_field_deg: 40.7
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, image
capturing module, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.72 mm at f/2.35, with a half field of 40.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.186 | air | stop in the patent, stop |
| 2 | 1.595 | 0.582 | 1.546 / 56.14 | 1 in the patent, element 1, asphere |
| 3 | 4.661 | 0.082 | air | 2 in the patent, asphere |
| 4 | 4.38 | 0.359 | 1.546 / 56.14 | 3 in the patent, element 2, asphere |
| 5 | 11.905 | 0.104 | air | 4 in the patent, asphere |
| 6 | -11.376 | 0.25 | 1.666 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 45.334 | 0.267 | air | 6 in the patent, asphere |
| 8 | -36.34 | 0.469 | 1.645 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 6.019 | 0.213 | air | 8 in the patent, asphere |
| 10 | 2.792 | 0.563 | 1.546 / 56.14 | 9 in the patent, element 5, asphere |
| 11 | -3.239 | 0.335 | air | 10 in the patent, asphere |
| 12 | 42.968 | 0.332 | 1.546 / 56.14 | 11 in the patent, element 6, asphere |
| 13 | 1.273 | 0.306 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.518 / 64.17 | 13 in the patent |
| 15 | infinity | 0.405 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.5063 | 1.2343E-01 | -3.5574E-02 | -1.4887E-01 | 5.5035E-01 | -9.6839E-01 | 8.4884E-01 | -2.9575E-01 |
| 3 | -27.815 | 1.7025E-02 | -1.5097E-01 | 8.6413E-01 | -4.0326E+00 | 1.2887E+01 | -2.5792E+01 | 2.9776E+01 |
| 4 | -29.778 | 1.5768E-02 | -1.1558E-01 | 2.9603E-01 | -6.5899E-01 | 4.7754E-01 | 1.9889E+00 | -6.9951E+00 |
| 5 | -50 | -1.0198E-01 | -3.5503E-01 | 5.0015E-01 | -4.9904E-01 | -5.3923E-01 | 4.3659E+00 | -6.5371E+00 |
| 6 | -50 | -2.9724E-02 | -4.504E-01 | 1.0993E+00 | -2.5839E+00 | 5.5318E+00 | -5.7332E+00 | 2.0932E+00 |
| 7 | -50 | 7.8166E-02 | -1.3055E-01 | 3.0334E-01 | -1.77E-01 | 8.3462E-02 | -3.5624E-02 | 0 |
| 8 | 50 | -1.1855E-01 | 3.1379E-01 | -1.1106E+00 | 3.1337E+00 | -6.4922E+00 | 9.0173E+00 | -7.9609E+00 |
| 9 | -40 | -2.3157E-01 | 2.7801E-01 | -3.307E-01 | 3.3921E-01 | -2.6336E-01 | 1.4073E-01 | -4.8976E-02 |
| 10 | -10.471 | -2.6293E-02 | -1.1601E-01 | 2.6617E-01 | -3.5516E-01 | 2.9292E-01 | -1.5578E-01 | 5.0456E-02 |
| 11 | -40 | 5.9267E-02 | -1.4506E-01 | 1.8389E-01 | -1.2213E-01 | 4.2033E-02 | -6.3361E-03 | -1.6693E-04 |
| 12 | -40 | -3.5643E-01 | 1.8077E-01 | -2.1699E-02 | -4.7093E-03 | -2.632E-04 | 9.6616E-04 | -2.6272E-04 |
| 13 | -6.6 | -2.2035E-01 | 1.7447E-01 | -1.0091E-01 | 4.1607E-02 | -1.1985E-02 | 2.3053E-03 | -2.7954E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | -1.7176E+01 | 3.7324E+00 |
| 4 | 9.3333E+00 | -4.2858E+00 |
| 5 | 3.1102E+00 | 0 |
| 6 | 3.8153E-03 | 0 |
| 7 | 0 | 0 |
| 8 | 4.0233E+00 | -8.8841E-01 |
| 9 | 1.047E-02 | -1.1096E-03 |
| 10 | -8.7868E-03 | 6.1879E-04 |
| 11 | 1.6715E-04 | -1.4419E-05 |
| 12 | 2.9382E-05 | -1.2429E-06 |
| 13 | 1.9344E-05 | -5.8448E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.72 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.16 | mm | 0.0333 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.48 | mm | 0.0998 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.62 | mm | 0.109 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.98 | mm | 0.0638 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.41 | mm | 0.0193 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms, object
  distance.
- Index: The text says that focal length, refractive index and Abbe number are values at 555 nm.
