# Wide-angle lens, 6 elements, 2.77 mm, f/2.2

- lens: US9335522B2/embodiment-7
- source: US9335522B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- f_number: 2.2
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 2.77 mm at f/2.2, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop |
| 2 | 2.13 | 0.305 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.429 | 0.105 | air | asphere |
| 4 | 2.668 | 0.275 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.107 | 0.211 | air | asphere |
| 6 | -57.646 | 0.566 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.489 | 0.288 | air | asphere |
| 8 | -0.509 | 0.297 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.168 | 0.05 | air | asphere |
| 10 | 1.743 | 0.479 | 1.544 / 55.9 | element 5, asphere |
| 11 | -7.166 | 0.05 | air | asphere |
| 12 | 0.865 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.769 | 0.8 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.039287 | -6.0535E-02 | 4.4784E-02 | -2.2765E-01 | 0 | 0 | 0 | 0 |
| 3 | 25.862 | -2.9398E-01 | 1.337E-02 | -1.6745E-01 | 0 | 0 | 0 | 0 |
| 4 | -16.294 | -2.6584E-01 | 6.6014E-02 | -3.8208E-01 | 5.2279E-01 | 0 | 0 | 0 |
| 5 | -6.5803 | -2.0782E-01 | -2.5255E-02 | -3.2714E-01 | 7.2621E-01 | -5.1072E-01 | 0 | 0 |
| 6 | 90 | -1.2538E-01 | -2.2259E-01 | 7.0051E-01 | -2.6224E+00 | 3.5813E+00 | -1.7273E+00 | 0 |
| 7 | 0.99535 | -1.7933E-03 | -1.852E-01 | 3.6969E-01 | -5.3779E-01 | 2.8523E-02 | 3.3421E-01 | 0 |
| 8 | -1.2474 | 5.5187E-01 | -1.6732E+00 | 3.2554E+00 | -4.4593E+00 | 3.4673E+00 | -1.028E+00 | 0 |
| 9 | -1.117 | -2.7048E-02 | 7.9046E-02 | -1.3649E-01 | 1.7069E-01 | -9.1841E-02 | 2.0284E-02 | 0 |
| 10 | -13.111 | 1.3394E-01 | -7.475E-02 | 4.9322E-03 | 3.3851E-03 | -6.984E-04 | 1.8911E-05 | 0 |
| 11 | -0.83031 | 3.3096E-01 | -2.1194E-01 | 5.3154E-02 | -2.9782E-03 | -8.9645E-04 | 1.1009E-04 | 0 |
| 12 | -3.3965 | -2.9191E-02 | -8.6531E-02 | 3.2336E-02 | 4.1867E-03 | -3.9893E-03 | 7.171E-04 | -4.2043E-05 |
| 13 | -2.9169 | -4.4299E-02 | -6.4406E-02 | 4.8297E-02 | -1.5294E-02 | 2.57E-03 | -2.26E-04 | 8.2594E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.21 | mm | 0.0577 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 28.44 | mm | 0.228 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.71 | mm | 0.0137 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 44.33 | mm | 0.355 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 44.7636): nearly powerless last element, so its
  printed focal length is very sensitive to rounding; 44.33 vs 44.76.
