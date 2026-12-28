# Miniature camera lens, 3 elements, 1.71 mm, f/2.45

- lens: US8724235B2/embodiment-5
- source: US8724235B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.71
- f_number: 2.45
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.71 mm at f/2.45, with a half field of
37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.39343 | 0.402 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.60069 | -0.048 | air | asphere |
| 3 | infinity | 0.374 | air | stop |
| 4 | -0.32776 | 0.233 | 1.64 / 23.3 | element 2, asphere |
| 5 | -0.42059 | 0.04 | air | asphere |
| 6 | 1.72482 | 0.48 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.44933 | 0.2 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.1 | air |  |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.147 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -30.6219 | 8.68037E-01 | -9.26242E+00 | 3.15216E+01 | -8.34567E+01 | 0 | 0 |
| 2 | 0 | -1.08757E+00 | 1.6045E+00 | -1.75517E+01 | 6.85792E+01 | 0 | 0 |
| 4 | -1.56705 | -1.19908E+00 | 1.44074E+01 | 4.23773E+01 | -2.74531E+02 | -3.92894E+01 | 0 |
| 5 | -2.14534 | -1.07927E+00 | 8.62823E+00 | 1.35041E+01 | -5.65339E+01 | -2.02685E+00 | 0 |
| 6 | -26.388 | 4.28386E-02 | -1.39005E-01 | 7.96876E-02 | 4.82155E-02 | -3.2329E-02 | 0 |
| 7 | -34.5754 | -3.77127E-01 | 6.67E-01 | -9.33889E-01 | 7.30652E-01 | -3.4859E-01 | 8.67165E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.71 | mm | 0.00684 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.44 | mm | 0.0115 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -112.16 | mm | 0.897 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -43.2 | mm | 0.346 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `f_element2` (calculated -113.177): weak meniscus; printed d=0.233 and radii
  are too coarse for f2 (a change of 0.0005 in d moves it from -113 to -125).
