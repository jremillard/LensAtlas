# Miniature camera lens, 5 elements, 3.65 mm, f/2.1

- lens: US11092785B2/embodiment-2
- source: US11092785B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.65
- f_number: 2.1
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−−+−, +−0+−, +−++−, +−+−−, or +−−−− refractive powers, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.65 mm
at f/2.1, with a half field of 41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.304 | air | stop |
| 2 | 1.313 | 0.589 | 1.542 / 62.9 | element 1, asphere |
| 3 | 5.537 | 0.127 | air | asphere |
| 4 | -55.985 | 0.212 | 1.669 / 19.5 | element 2, asphere |
| 5 | 7.318 | 0.143 | air | asphere |
| 6 | infinity | 0.131 | air |  |
| 7 | 191.205 | 0.379 | 1.566 / 37.4 | element 3, asphere |
| 8 | 66.52 | 0.385 | air | asphere |
| 9 | 4.987 | 0.386 | 1.582 / 30.2 | element 4, asphere |
| 10 | 14.938 | 0.331 | air | asphere |
| 11 | 3.095 | 0.64 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.404 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.361 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.096438 | -2.4309E-02 | 6.3861E-02 | -3.1702E-01 | 6.4689E-01 | -8.8444E-01 | 6.0999E-01 | -2.1272E-01 |
| 3 | 6.5071 | -9.7493E-02 | -1.4112E-01 | 8.3914E-01 | -2.6984E+00 | 4.7168E+00 | -4.3259E+00 | 1.5838E+00 |
| 4 | 99 | -1.0333E-01 | 1.2748E-01 | 1.2442E+00 | -4.9328E+00 | 9.6861E+00 | -9.6292E+00 | 3.8266E+00 |
| 5 | -43.484 | -5.8075E-02 | 5.5024E-01 | -1.21E+00 | 4.3195E+00 | -9.3477E+00 | 1.0915E+01 | -4.9873E+00 |
| 7 | -99 | -3.0287E-01 | 2.8045E-01 | -1.0074E+00 | 3.2636E+00 | -7.2161E+00 | 8.7239E+00 | -4.0819E+00 |
| 8 | 99 | -1.8951E-01 | -6.4183E-01 | 3.8909E+00 | -1.3091E+01 | 2.7205E+01 | -3.5355E+01 | 2.795E+01 |
| 9 | -33.482 | 2.2447E-02 | -4.2043E-01 | 1.0153E+00 | -1.9449E+00 | 2.3971E+00 | -1.978E+00 | 1.041E+00 |
| 10 | -99 | -7.2088E-02 | -4.7039E-02 | 1.8774E-01 | -3.1107E-01 | 2.4587E-01 | -1.0095E-01 | 2.173E-02 |
| 11 | -2.5697 | -4.2763E-01 | 2.0137E-01 | -2.038E-02 | -1.3477E-02 | 5.993E-03 | -1.1444E-03 | 1.1789E-04 |
| 12 | -0.98825 | -3.7168E-01 | 2.5377E-01 | -1.4307E-01 | 5.734E-02 | -1.5308E-02 | 2.6051E-03 | -2.6822E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -1.2175E+01 | 2.2252E+00 |
| 9 | -3.0392E-01 | 3.6712E-02 |
| 10 | -2.1939E-03 | 6.7214E-05 |
| 11 | -6.2502E-06 | 1.274E-07 |
| 12 | 1.5143E-05 | -3.5925E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.66 | mm | 0.0773 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -180.41 | mm | 1.44 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.67 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.55 | mm | 0.0444 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
