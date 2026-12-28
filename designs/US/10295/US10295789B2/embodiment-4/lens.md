# Miniature camera lens, 4 elements, 5.41 mm, f/2.4

- lens: US10295789B2/embodiment-4
- source: US10295789B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.41
- f_number: 2.4
- half_field_deg: 22.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 5.41 mm at f/2.4, with a
half field of 22.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.393 | air |  |
| 2 | infinity | -0.393 | air | stop |
| 3 | 1.642 | 0.99 | 1.535 / 55.6 | element 1, asphere |
| 4 | -10.494 | 0.032 | air | asphere |
| 5 | 35.985 | 0.449 | 1.636 / 24 | element 2, asphere |
| 6 | 2.326 | 1.579 | air | asphere |
| 7 | -15.095 | 0.544 | 1.636 / 24 | element 3, asphere |
| 8 | -3.79 | 0.412 | air | asphere |
| 9 | -2.338 | 0.274 | 1.535 / 55.6 | element 4, asphere |
| 10 | -100 | 0.429 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.4753 | 3.8498E-02 | 3.9001E-03 | -3.428E-03 | 2.242E-03 | 8.8556E-04 | -1.3559E-03 |
| 4 | -1.9876 | 1.2495E-03 | 9.3998E-03 | -1.2301E-02 | 3.42E-03 | -2.4382E-03 | -1.9904E-04 |
| 5 | 475.22 | -1.4565E-02 | 2.1774E-02 | -1.0482E-02 | -3.0434E-04 | -1.6784E-04 | -1.2267E-04 |
| 6 | 0.43163 | 1.9595E-02 | 1.5518E-02 | 4.4677E-02 | -3.6029E-02 | 1.9718E-02 | 7.0109E-03 |
| 7 | 26.03 | -6.0824E-02 | 2.6529E-02 | -7.6174E-02 | 4.9254E-02 | -2.0233E-02 | 2.39E-03 |
| 8 | 4.1352 | -2.9009E-02 | 4.6982E-02 | -8.4083E-02 | 5.2498E-02 | -1.6421E-02 | 2.0394E-03 |
| 9 | 0.44459 | -3.7602E-02 | 4.8448E-02 | -5.8492E-02 | 3.8441E-02 | -1.121E-02 | 1.1971E-03 |
| 10 | -500 | -5.0638E-02 | -2.1227E-03 | 6.9737E-03 | -2.4901E-03 | 3.3475E-04 | -2.034E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.41 | mm | 0.0216 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.9 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.75 | mm | 0.062 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.46 | mm | 0.0357 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
