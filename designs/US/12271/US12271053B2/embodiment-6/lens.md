# Infrared lens, 4 elements, 4.46 mm, f/1.84

- lens: US12271053B2/embodiment-6
- source: US12271053B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.46
- f_number: 1.84
- half_field_deg: 35.7
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.46 mm at f/1.84, with a half field of 35.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.8605 | 0.67 | 1.553 / 37.4 | element 1, asphere |
| 2 | 3.0999 | 1.271 | air | asphere |
| 3 | 3.4266 | 1.437 | 1.634 / 20.4 | element 2, asphere |
| 4 | -11.2065 | 0.046 | air | asphere |
| 5 | infinity | 0.85 | air | stop |
| 6 | -4.0061 | 1.968 | 1.641 / 19.5 | element 3, asphere |
| 7 | -1.776 | 0.06 | air | asphere |
| 8 | 2.9071 | 0.637 | 1.656 / 18.4 | element 4, asphere |
| 9 | 1.4876 | 1 | air | asphere |
| 10 | infinity | 0.7 | 1.508 / 64.2 |  |
| 11 | infinity | 2.078 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 53.6132 | 5.8324003E-03 | -4.79327741E-04 | -1.39029317E-05 | 5.77677176E-06 | -7.7345609E-07 | 0 | 0 |
| 2 | 1.05607 | 1.04926591E-02 | -1.17675202E-03 | 2.1739732E-03 | -1.18636774E-03 | 3.60777631E-04 | -4.08161888E-05 | 0 |
| 3 | 0.241408 | -1.47086307E-04 | 6.02074738E-04 | 1.93423681E-04 | -1.17576558E-04 | 5.16964788E-05 | -7.99483506E-06 | 0 |
| 4 | -22.4555 | -6.47836951E-03 | 2.87793186E-04 | -4.76984897E-04 | 4.55754608E-04 | -1.6382029E-04 | 2.04565955E-05 | 0 |
| 6 | -1.0503 | -1.33178208E-02 | -9.06275389E-03 | 8.19287709E-03 | -8.36384902E-03 | 4.59032387E-03 | -1.3696685E-03 | 1.61075183E-04 |
| 7 | -4.59648 | -3.12549389E-02 | 7.16172098E-03 | -2.41573072E-03 | 5.73397548E-04 | -8.70843899E-05 | 6.24838E-06 | -5.9882865E-08 |
| 8 | -10.1364 | 1.08784158E-02 | -3.89743938E-03 | -9.00799811E-06 | 2.12311178E-04 | -5.50349562E-05 | 5.31770621E-06 | -1.50514209E-07 |
| 9 | -4.87032 | 7.70761554E-03 | -3.72253437E-04 | -1.59527993E-03 | 7.34796695E-04 | -1.63339998E-04 | 1.84240884E-05 | -8.30137788E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.46 | mm | 0.0178 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.68 | mm | 0.0534 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.65 | mm | 0.0452 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
