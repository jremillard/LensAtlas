# Miniature camera lens, 6 elements, 4.32 mm, f/1.47

- lens: US9507126B2/embodiment-1
- source: US9507126B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 1.47
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.32 mm at f/1.47, with a half field of 34.9 degrees.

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
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.329 | air | stop |
| 2 | 2.663 | 0.763 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.004 | 0.054 | air | asphere |
| 4 | 2.485 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.572 | 0.297 | air | asphere |
| 6 | 3.425 | 0.914 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.759 | 0.416 | air | asphere |
| 8 | -1.265 | 0.3 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.357 | 0.03 | air | asphere |
| 10 | 2.167 | 0.35 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.989 | 0.679 | air | asphere |
| 12 | 4.272 | 0.701 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.902 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.53043 | 3.6435E-03 | -2.6426E-02 | 2.685E-02 | -2.0212E-02 | 6.6982E-03 | -9.0366E-04 | 0 |
| 3 | 33.74 | 2.9326E-02 | -1.1488E-01 | 8.6147E-02 | -3.6068E-02 | 8.5785E-03 | -9.7086E-04 | 0 |
| 4 | -31.105 | 1.2237E-01 | -3.5292E-01 | 3.3899E-01 | -1.747E-01 | 5.1405E-02 | -6.8829E-03 | 0 |
| 5 | -10.749 | 1.4643E-01 | -3.3831E-01 | 3.4396E-01 | -2.0029E-01 | 6.5817E-02 | -9.0148E-03 | 0 |
| 6 | -59.046 | 1.2056E-01 | -2.1079E-01 | 1.9913E-01 | -1.3447E-01 | 4.8501E-02 | -6.5029E-03 | 0 |
| 7 | -90 | -1.1771E-01 | 9.3098E-02 | -1.1988E-01 | 9.6025E-02 | -4.656E-02 | 1.2717E-02 | -1.5139E-03 |
| 8 | -1.0061 | 1.5845E-01 | -2.1896E-01 | 1.9455E-01 | -8.9587E-02 | 2.0693E-02 | -1.8289E-03 | 0 |
| 9 | -11.199 | -1.0562E-01 | 3.4777E-02 | 6.4581E-03 | -7.7653E-04 | -3.0383E-03 | 8.4999E-04 | 0 |
| 10 | -1.8324 | 2.5449E-02 | -1.1503E-01 | 8.1751E-02 | -3.9256E-02 | 9.6513E-03 | -9.4818E-04 | 0 |
| 11 | -37.048 | 1.4206E-01 | -1.6189E-01 | 8.4626E-02 | -3.0721E-02 | 6.5012E-03 | -5.5321E-04 | 0 |
| 12 | 1.9061 | -1.9411E-01 | 7.1038E-02 | -1.882E-02 | -8.0841E-04 | 1.8479E-03 | -3.3802E-04 | 1.5772E-05 |
| 13 | -0.90134 | -1.6722E-01 | 7.3886E-02 | -2.6389E-02 | 6.1865E-03 | -8.7618E-04 | 6.7581E-05 | -2.173E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.47 | mm | 0.0598 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 108.03 | mm | 0.864 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -144 | mm | 1.15 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.21 | mm | 0.0577 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 106.975): nearly powerless element (printed 108.03,
  calc 106.98); rounding of the printed radii accounts for it.
