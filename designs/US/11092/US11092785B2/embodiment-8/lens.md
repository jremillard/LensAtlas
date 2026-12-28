# Miniature camera lens, 5 elements, 3.63 mm, f/2.1

- lens: US11092785B2/embodiment-8
- source: US11092785B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.63
- f_number: 2.1
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly
comprising five lenses of +−−+−, +−0+−, +−++−, +−+−−, or +−−−− refractive powers, image capturing
unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.63 mm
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
| 1 | infinity | -0.3 | air | stop |
| 2 | 1.317 | 0.578 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.572 | 0.084 | air | asphere |
| 4 | 110.524 | 0.231 | 1.669 / 19.5 | element 2, asphere |
| 5 | 5.026 | 0.163 | air | asphere |
| 6 | infinity | 0.155 | air |  |
| 7 | -16.019 | 0.369 | 1.566 / 37.4 | element 3, asphere |
| 8 | -12.037 | 0.44 | air | asphere |
| 9 | 3.868 | 0.364 | 1.566 / 37.4 | element 4, asphere |
| 10 | 7.446 | 0.299 | air | asphere |
| 11 | 3.134 | 0.646 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.394 | 0.4 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.09659 | -1.2079E-02 | 5.0041E-02 | -1.4648E-01 | 9.215E-02 | 2.4061E-02 | -1.0582E-01 | -6.973E-03 |
| 3 | 10.907 | -1.2199E-01 | -2.0155E-01 | 1.6217E+00 | -5.0937E+00 | 8.4118E+00 | -7.288E+00 | 2.5426E+00 |
| 4 | 96.462 | -1.1045E-01 | 1.3363E-01 | 1.4066E+00 | -5.652E+00 | 1.0654E+01 | -1.004E+01 | 3.7567E+00 |
| 5 | -16.875 | -6.9775E-03 | 4.6091E-01 | -8.7789E-01 | 2.8672E+00 | -6.3912E+00 | 8.0849E+00 | -4.0225E+00 |
| 7 | 99 | -2.7128E-01 | 2.8499E-01 | -1.906E+00 | 7.824E+00 | -1.804E+01 | 2.1096E+01 | -9.4989E+00 |
| 8 | 38.335 | -1.9361E-01 | -4.2652E-01 | 2.3124E+00 | -7.1301E+00 | 1.3704E+01 | -1.6361E+01 | 1.1612E+01 |
| 9 | -11.516 | 3.7036E-02 | -4.0542E-01 | 9.0564E-01 | -1.4907E+00 | 1.5288E+00 | -1.0355E+00 | 4.5276E-01 |
| 10 | -96.087 | -4.197E-02 | -9.3767E-02 | 2.9072E-01 | -4.42E-01 | 3.4185E-01 | -1.4588E-01 | 3.5181E-02 |
| 11 | -1.6185 | -4.6586E-01 | 2.2428E-01 | -1.2614E-02 | -2.6219E-02 | 1.1718E-02 | -2.498E-03 | 3.0096E-04 |
| 12 | -1.0001 | -3.9019E-01 | 2.7896E-01 | -1.6274E-01 | 6.7029E-02 | -1.8263E-02 | 3.1566E-03 | -3.2907E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -4.2681E+00 | 5.7467E-01 |
| 9 | -1.1214E-01 | 1.1672E-02 |
| 10 | -4.514E-03 | 2.4003E-04 |
| 11 | -1.9701E-05 | 5.4571E-07 |
| 12 | 1.8767E-05 | -4.485E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.88 | mm | 0.063 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 82.77 | mm | 0.662 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.71 | mm | 0.11 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
