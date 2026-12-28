# Miniature camera lens, 5 elements, 2.23 mm, f/2.2

- lens: US9244256B2/embodiment-10
- source: US9244256B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.23
- f_number: 2.2
- half_field_deg: 44.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.23 mm at f/2.2, with a half field of 44.8 degrees.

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
- Half field: 44.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.059 | air | stop |
| 2 | 1.567 | 0.281 | 1.57 / 57 | element 1, asphere |
| 3 | 1.86 | 0.084 | air | asphere |
| 4 | 1.711 | 0.2 | 1.66 / 20 | element 2, asphere |
| 5 | 1.557 | 0.113 | air | asphere |
| 6 | 4.771 | 0.574 | 1.57 / 57 | element 3, asphere |
| 7 | -1.203 | 0.429 | air | asphere |
| 8 | -0.314 | 0.245 | 1.66 / 20 | element 4, asphere |
| 9 | -0.524 | 0.05 | air | asphere |
| 10 | 0.965 | 0.621 | 1.54 / 59 | element 5, asphere |
| 11 | 2.123 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 4.4056 | -1.9631E-01 | 2.9566E-01 | -2.4934E+00 | 6.088E+00 | -1.5759E+01 | 2.0932E+01 | -1.0994E+01 |
| 3 | -21.578 | -6.8799E-02 | 3.2622E-01 | -1.5943E+00 | 1.5227E+00 | -5.4829E+00 | 3.1964E+00 | -2.3009E+00 |
| 4 | -39.409 | -1.0971E-01 | -2.2118E+00 | 9.9105E+00 | -3.0836E+01 | 4.6295E+01 | -4.9792E+01 | 1.6725E+01 |
| 5 | -10.596 | -4.8735E-01 | 2.6439E-01 | -6.8266E-02 | -2.0989E+00 | 3.2044E+00 | -5.7311E+00 | 5.0065E+00 |
| 6 | 31.781 | -3.2441E-01 | 1.2304E-01 | -2.6129E+00 | 9.3494E+00 | -1.8141E+01 | 1.7754E+01 | -8.0636E+00 |
| 7 | -5.6826 | -4.6199E-01 | 4.0863E-01 | -1.5058E+00 | 2.3853E+00 | -1.5706E+00 | -7.8929E-01 | 1.8075E+00 |
| 8 | -1.7837 | 1.892E-01 | -2.0424E+00 | -2.1459E+00 | 3.0699E+01 | -7.5E+01 | 7.7224E+01 | -2.9107E+01 |
| 9 | -1.2 | 1.1925E+00 | -3.6845E+00 | 5.615E+00 | -3.3381E+00 | -9.3155E-01 | 1.9507E+00 | -5.9756E-01 |
| 10 | -3.3716 | -7.3764E-02 | 8.1574E-02 | -2.7659E-01 | 3.3835E-01 | -2.0858E-01 | 6.2582E-02 | -7.168E-03 |
| 11 | -90 | 4.4864E-01 | -7.1997E-01 | 5.7691E-01 | -2.802E-01 | 8.0845E-02 | -1.2806E-02 | 8.6503E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.23 | mm | 0.00892 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.93 | mm | 0.103 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -54.19 | mm | 0.434 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.21 | mm | 0.0177 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
