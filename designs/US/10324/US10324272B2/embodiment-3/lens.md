# Miniature camera lens, 7 elements, 5.75 mm, f/2.35

- lens: US10324272B2/embodiment-3
- source: US10324272B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.75
- f_number: 2.35
- half_field_deg: 22.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 7 elements and 14 aspheric surfaces.
The focal length is 5.75 mm at f/2.35, with a half field of 22.3 degrees.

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
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.55 | air | stop |
| 2 | 1.675 | 1.031 | 1.544 / 55.9 | element 1, asphere |
| 3 | -89.251 | 0.112 | air | asphere |
| 4 | 13.253 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.867 | 0.259 | air | asphere |
| 6 | 19.803 | 0.412 | 1.544 / 55.9 | element 3, asphere |
| 7 | 7.902 | 0.132 | air | asphere |
| 8 | -108.983 | 0.582 | 1.66 / 20.4 | element 4, asphere |
| 9 | 29.211 | 0.05 | air | asphere |
| 10 | 13.49 | 1.328 | 1.514 / 56.8 | element 5, asphere |
| 11 | -15.441 | 0.489 | air | asphere |
| 12 | -78.014 | 0.374 | 1.514 / 56.8 | element 6, asphere |
| 13 | 2.969 | 0.084 | air | asphere |
| 14 | 16.547 | 0.606 | 1.66 / 20.4 | element 7, asphere |
| 15 | 14.159 | 0.2 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.155 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.092782 | 8.7125E-03 | -5.4834E-03 | 1.4027E-02 | -9.605E-03 | 3.6229E-03 | 0 | 0 |
| 3 | -90 | -5.3104E-03 | -2.0525E-03 | 1.9304E-01 | -3.3362E-01 | 2.3879E-01 | -6.5074E-02 | 0 |
| 4 | -73.778 | -9.9997E-02 | 1.9632E-01 | 1.367E-01 | -5.4887E-01 | 4.7763E-01 | -1.4801E-01 | 0 |
| 5 | -6.9228 | -6.0818E-02 | 2.9494E-01 | -5.7259E-02 | -1.3003E-01 | 8.1992E-02 | 0 | 0 |
| 6 | -23.179 | -4.4294E-02 | 7.364E-02 | 1.1698E-01 | -2.4088E-01 | 1.5426E-01 | -4.6144E-02 | 0 |
| 7 | 21.975 | -3.0941E-02 | 2.9239E-02 | 5.9661E-02 | -1.3272E-01 | 7.6131E-02 | -2.088E-02 | 0 |
| 8 | -90 | -2.6123E-02 | 1.1241E-02 | 4.7749E-03 | -4.2512E-03 | 0 | 0 | 0 |
| 9 | -90 | -6.7893E-03 | -6.0032E-04 | 4.2243E-04 | 3.7237E-03 | 0 | 0 | 0 |
| 10 | -73.255 | -1.3151E-02 | -2.2157E-03 | 3.6867E-03 | 1.2106E-03 | 0 | 0 | 0 |
| 11 | 60.976 | -3.7885E-02 | 5.0093E-03 | 1.6701E-03 | 3.0316E-05 | 0 | 0 | 0 |
| 12 | -90 | -1.6601E-01 | -3.2044E-02 | 8.0621E-02 | -3.4754E-02 | 3.1866E-03 | 1.553E-03 | -3.5289E-04 |
| 13 | 0.32526 | -1.8399E-01 | 3.9624E-02 | 3.1846E-02 | -2.7449E-02 | 8.8473E-03 | -1.3762E-03 | 8.5499E-05 |
| 14 | 56.045 | -9.8927E-02 | 9.2516E-02 | -4.9314E-02 | 1.3963E-02 | -2.3311E-03 | 2.2457E-04 | -9.2682E-06 |
| 15 | -90 | -8.3537E-02 | 6.9279E-02 | -3.2218E-02 | 8.0566E-03 | -1.1653E-03 | 9.2499E-05 | -3.0202E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.75 | mm | 0.023 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.78 | mm | 0.0462 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.46 | mm | 0.196 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -34.85 | mm | 0.279 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.24 | mm | 0.114 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.56 | mm | 0.0445 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -165.38 | mm | 1.32 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
