# Miniature camera lens, 6 elements, 6.38 mm, f/2.85

- lens: US9726858B2/embodiment-4
- source: US9726858B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.38
- f_number: 2.85
- half_field_deg: 16.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.38 mm at f/2.85, with a half field of 16.8 degrees.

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
- Half field: 16.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.559 | air | stop |
| 2 | 1.414 | 0.841 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.097 | 0.058 | air | asphere |
| 4 | 38.283 | 0.274 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.278 | 0.506 | air | asphere |
| 6 | -24.411 | 0.24 | 1.53 / 55.8 | element 3, asphere |
| 7 | 3.81 | 1.097 | air | asphere |
| 8 | -2.06 | 0.27 | 1.614 / 25.6 | element 4, asphere |
| 9 | -1.904 | 0.268 | air | asphere |
| 10 | -7.118 | 0.712 | 1.634 / 23.8 | element 5, asphere |
| 11 | -9.851 | 0.168 | air | asphere |
| 12 | -1.519 | 0.25 | 1.535 / 55.7 | element 6, asphere |
| 13 | -3.802 | 0.25 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.194 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.13133 | 1.3169E-02 | -9.3443E-03 | 4.2152E-02 | -5.1706E-02 | 2.3322E-02 | 0 |
| 3 | -25.133 | -1.0013E-03 | 1.0976E-01 | -1.8963E-01 | 1.8647E-01 | -6.8709E-02 | 0 |
| 4 | -90 | -1.189E-01 | 3.2327E-01 | -3.5207E-01 | 3.3698E-01 | -1.6222E-01 | 0 |
| 5 | 1.3083 | -1.0944E-01 | 4.482E-01 | -5.2139E-01 | 1.0735E+00 | -5.9598E-01 | 0 |
| 6 | 13.003 | 1.0662E-01 | 1.3532E-01 | 2.0243E-02 | 2.331E-02 | -9.6274E-02 | 0 |
| 7 | 14.709 | 1.2441E-01 | 1.4936E-01 | -2.8007E-01 | 4.8632E-01 | -3.9461E-01 | 0 |
| 8 | -34.192 | -3.7788E-02 | 2.0221E-02 | 2.8095E-04 | -1.5557E-04 | 1.2232E-03 | 0 |
| 9 | -38.337 | 3.4273E-02 | 1.2377E-02 | 3.5032E-03 | -1.2182E-03 | -6.184E-04 | 0 |
| 10 | 19.029 | 6.4857E-02 | -1.1021E-01 | 8.3555E-02 | -2.9892E-02 | 5.5305E-03 | -2.9012E-04 |
| 11 | 25.433 | -1.2481E-02 | -1.2544E-01 | 9.5064E-02 | -3.6001E-02 | 5.7438E-03 | 9.0034E-06 |
| 12 | -34.196 | -3.346E-01 | 3.4229E-01 | -1.7073E-01 | 4.1094E-02 | -3.8226E-03 | 1.2674E-05 |
| 13 | -4.6231 | -2.0434E-01 | 2.616E-01 | -1.3282E-01 | 3.5989E-02 | -5.3851E-03 | 3.4624E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.38 | mm | 0.0255 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.68 | mm | 0.197 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -45.02 | mm | 0.36 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.92 | mm | 0.0394 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 9, 10, 11 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
