# Wide-angle lens, 6 elements, 1.42 mm, f/2.5

- lens: US8441746B2/embodiment-2
- source: US8441746B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.42
- f_number: 2.5
- half_field_deg: 80.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide angle photographic lens
assembly". It has 6 elements and 10 aspheric surfaces. The focal length is 1.42 mm at f/2.5, with a
half field of 80.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.124 | 1.17 | 1.804 / 46.6 | element 1 |
| 2 | 2.5 | 2.449 | air |  |
| 3 | -5.6785 | 2.9 | 1.621 / 24.4 | element 2, asphere |
| 4 | -1.42899 | 0.1 | air | asphere |
| 5 | infinity | 0.016 | air | stop |
| 6 | 100 | 0.45 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.21637 | 0.132 | air | asphere |
| 8 | 1.23409 | 1.113 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.93696 | 0.106 | air | asphere |
| 10 | -0.67832 | 0.346 | 1.633 / 23.4 | element 5, asphere |
| 11 | 18.5431 | 0.285 | air | asphere |
| 12 | 1.78713 | 1.511 | 1.544 / 55.9 | element 6, asphere |
| 13 | -2.69718 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.1 |  |
| 15 | infinity | 0.3 | air |  |
| 16 | infinity | 0.4 | 1.516 / 64.1 |  |
| 17 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.2293 | -1.48254E-02 | 6.46417E-03 | -6.35613E-04 | -6.82952E-05 | -2.98794E-15 |
| 4 | -11.1495 | 3.805E-02 | 2.83858E-02 | -5.26089E-02 | 2.4055E-02 | -2.96919E-15 |
| 6 | -80 | 3.21876E-01 | -2.33397E-01 | 1.73257E-01 | -3.72079E-02 | -2.96919E-15 |
| 7 | -14.8938 | -1.64771E-01 | 9.72067E-02 | 1.5797E-02 | 4.09259E-02 | -2.96919E-15 |
| 8 | -9.67896 | -1.15571E-01 | -5.92601E-02 | -1.38754E-01 | -1.57663E-01 | -2.96919E-15 |
| 9 | -1.0574 | -5.91238E-02 | -4.77129E-02 | 7.32534E-02 | -7.2959E-02 | -2.96919E-15 |
| 10 | -1.8929 | -8.51472E-02 | 5.42903E-02 | 7.83195E-02 | -2.98226E-02 | -2.96919E-15 |
| 11 | 199.543 | 5.00027E-02 | 2.43128E-02 | -1.39712E-02 | -9.45365E-04 | 0 |
| 12 | -10.8437 | 2.19775E-03 | -1.2719E-02 | 6.35827E-03 | -6.86662E-04 | 0 |
| 13 | -21.7061 | -9.49479E-02 | 4.72332E-02 | -1.79913E-02 | 2.9647E-03 | -2.96919E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.42 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.44 | mm | 0.0195 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.27 | mm | 0.0182 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.22 | mm | 0.00976 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.03 | mm | 0.00824 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Corrected misprint:** the aspheric term A10 of surface 10 is -2.98226E-02, not 2.98226E-02; the
  sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge of
  the field are now 1.2, 2.8, 4.2, 5.3 micrometers (rms radius); with the printed value they are
  1.4, 19, 62, 260. No other single wrong digit, sign or power of ten in the table does as well, and
  the printed focal lengths don't depend on this value.
