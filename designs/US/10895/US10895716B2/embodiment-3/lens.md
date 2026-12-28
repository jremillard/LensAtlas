# Infrared lens, 6 elements, 2.69 mm, f/1.6

- lens: US10895716B2/embodiment-3
- source: US10895716B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 1.6
- half_field_deg: 42.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 6
elements and 12 aspheric surfaces. The focal length is 2.69 mm at f/1.6, with a half field of 42.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.081 | air | stop |
| 2 | 2.172 | 0.384 | 1.649 / 18.4 | element 1, asphere |
| 3 | 2.472 | 0.113 | air | asphere |
| 4 | 1.194 | 0.18 | 1.649 / 18.4 | element 2, asphere |
| 5 | 1.409 | 0.194 | air | asphere |
| 6 | infinity | 0.048 | air |  |
| 7 | 7.53 | 0.553 | 1.649 / 18.4 | element 3, asphere |
| 8 | -2.934 | 0.246 | air | asphere |
| 9 | -0.802 | 0.271 | 1.649 / 18.4 | element 4, asphere |
| 10 | -1.262 | 0.08 | air | asphere |
| 11 | 3.71 | 0.445 | 1.649 / 18.4 | element 5, asphere |
| 12 | 137.878 | 0.094 | air | asphere |
| 13 | 1.153 | 0.418 | 1.649 / 18.4 | element 6, asphere |
| 14 | 0.949 | 0.6 | air | asphere |
| 15 | infinity | 0.15 | 1.508 / 64.2 |  |
| 16 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.4039 | -8.3541E-02 | -5.5239E-02 | 2.3252E-01 | -9.1784E-01 | 1.1973E+00 | -6.2656E-01 | 0 |
| 3 | -11.548 | -3.0504E-01 | 5.1028E-01 | -1.1423E+00 | 1.1462E+00 | -4.6474E-01 | -1.9223E-02 | 0 |
| 4 | -0.28889 | -5.1343E-01 | 5.6467E-01 | -1.6915E+00 | 3.1948E+00 | -4.6044E+00 | 4.5347E+00 | -2.0506E+00 |
| 5 | 0.2245 | -2.5309E-01 | -6.0509E-02 | 2.5145E-01 | -6.4342E-01 | 8.2869E-01 | -4.082E-01 | 0 |
| 7 | -32.895 | -1.2858E-01 | 2.6316E-01 | -1.2185E+00 | 3.028E+00 | -3.752E+00 | 1.7331E+00 | 0 |
| 8 | 0 | -1.6269E-01 | 1.3676E-01 | -3.9494E-01 | 2.5092E-01 | 5.2342E-01 | -8.2351E-01 | 3.3021E-01 |
| 9 | -0.61959 | 1.2623E-01 | 8.3405E-01 | -2.8695E+00 | 5.089E+00 | -4.5417E+00 | 2.0761E+00 | -3.9688E-01 |
| 10 | 0 | 2.3463E-01 | -6.4574E-01 | 1.4718E+00 | -1.8682E+00 | 1.5227E+00 | -6.9118E-01 | 1.3378E-01 |
| 11 | 1.9054 | 4.9065E-01 | -1.6219E+00 | 2.981E+00 | -3.7103E+00 | 2.9662E+00 | -1.4592E+00 | 3.9902E-01 |
| 12 | 90 | 4.7799E-01 | -1.0039E+00 | 1.315E+00 | -1.244E+00 | 7.7568E-01 | -2.9969E-01 | 6.4765E-02 |
| 13 | -1.8185 | -3.2306E-01 | -1.1484E-01 | 4.2135E-01 | -4.3931E-01 | 2.5903E-01 | -8.8774E-02 | 1.6404E-02 |
| 14 | -1.0179 | -5.5627E-01 | 4.1216E-01 | -2.5787E-01 | 1.2028E-01 | -3.7112E-02 | 7.0144E-03 | -7.3616E-04 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | -4.6016E-02 |
| 12 | -5.9389E-03 |
| 13 | -1.2633E-03 |
| 14 | 3.294E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.31 | mm | 0.146 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.08 | mm | 0.0726 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.42 | mm | 0.0354 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.86 | mm | 0.0469 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -41.9 | mm | 0.335 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element6` (calculated -42.697): weak element (-41.9); the 2% difference is
  within the rounding of the printed radii and indices.
