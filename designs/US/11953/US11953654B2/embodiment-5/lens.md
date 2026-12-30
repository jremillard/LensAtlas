# Miniature camera lens, 4 elements, 2.57 mm, f/2.45

- lens: US11953654B2/embodiment-5
- source: US11953654B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.57
- f_number: 2.45
- half_field_deg: 41.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 2.57 mm at f/2.45, with a half field of 41.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.08 | 0.355 | 1.544 / 56 | element 1, asphere |
| 3 | 4.301 | 0.121 | air | asphere |
| 4 | infinity | 0.185 | air |  |
| 5 | -1.646 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 6 | -2.287 | 0.348 | air | asphere |
| 7 | -2.877 | 0.4 | 1.544 / 56 | element 3, asphere |
| 8 | -0.747 | 0.192 | air | asphere |
| 9 | 6.804 | 0.3 | 1.544 / 56 | element 4, asphere |
| 10 | 0.72 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.83779 | 6.4438E-02 | -3.2503E-01 | 1.5519E+00 | -4.8776E+00 | 0 | 0 | 0 |
| 3 | -90 | -7.2116E-03 | -1.0667E+00 | 1.4672E+00 | -4.0314E+00 | 0 | 0 | 0 |
| 5 | 5.0821 | -4.0461E-01 | 1.1439E+00 | -9.4649E+00 | 4.299E+01 | -4.7987E+01 | 0 | 0 |
| 6 | -3.2601 | -2.3103E-01 | -3.2333E-01 | 3.7328E+00 | -1.3783E+01 | 3.9818E+01 | -3.6232E+01 | 0 |
| 7 | 1.9266 | 4.3412E-01 | -1.6621E-01 | -1.0939E+00 | 1.7202E+00 | -9.9177E-01 | 2.0674E-01 | 0 |
| 8 | -5.0378 | 1.1497E-01 | 1.0032E+00 | -2.7614E+00 | 3.1125E+00 | -1.8077E+00 | 5.3316E-01 | -6.3497E-02 |
| 9 | -40.503 | 8.2918E-03 | -3.6237E-01 | 4.3661E-01 | -2.3241E-01 | 6.5659E-02 | -9.649E-03 | 5.826E-04 |
| 10 | -5.873 | -1.4808E-01 | 4.9505E-02 | -1.2317E-02 | 1.2915E-03 | 8.0173E-04 | -3.3966E-04 | 3.6891E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.57 | mm | 0.0103 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.3 | mm | 0.0824 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 7, 8 are placed
  where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
