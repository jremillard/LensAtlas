# Infrared lens, 4 elements, 1.83 mm, f/2.5

- lens: US10768394B2/embodiment-10
- source: US10768394B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.83
- f_number: 2.5
- half_field_deg: 42.9
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.83 mm at f/2.5, with a half field of 42.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.082 | air | stop |
| 2 | -0.796 | 0.239 | 1.536 / 56.1 | element 1, asphere |
| 3 | -0.902 | 0.036 | air | asphere |
| 4 | -21.848 | 0.553 | 1.535 / 56 | element 2, asphere |
| 5 | -70.337 | 0.44 | air | asphere |
| 6 | 1.99 | 1.161 | 1.535 / 56 | element 3, asphere |
| 7 | -0.824 | 0.429 | air | asphere |
| 8 | -0.466 | 0.706 | 1.641 / 19.5 | element 4, asphere |
| 9 | -0.75 | 0.937 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.0596 | 7.5305E-01 | -1.521E+00 | 3.0399E+00 | -8.6984E-01 | 0 | 0 | 0 |
| 3 | 0.43075 | 1.0058E+00 | 1.927E-01 | -5.7916E+00 | 2.2768E+01 | 0 | 0 | 0 |
| 4 | 99 | -6.3512E-01 | 6.4212E-01 | -4.1628E+00 | 4.8426E+00 | 1.3024E+01 | 0 | 0 |
| 5 | 99 | -9.7949E-01 | 1.4516E+00 | -4.0285E+00 | 7.9359E+00 | -9.5981E+00 | 4.9403E+00 | 0 |
| 6 | -2.8915 | -3.1786E-01 | 2.6786E-02 | -6.7924E-02 | -4.7259E-01 | 7.8124E-01 | -2.8424E-01 | 0 |
| 7 | -0.90835 | 3.2093E-01 | -5.4348E-01 | 4.5296E-01 | -2.178E-01 | 2.6593E-02 | 1.5174E-02 | 0 |
| 8 | -2.1659 | -3.2352E-02 | -1.7156E-01 | 3.5531E-01 | -2.3322E-01 | 7.0004E-02 | -8.2173E-03 | 0 |
| 9 | -2.1405 | 2.3604E-02 | -8.0987E-02 | 6.3378E-02 | -1.351E-02 | -7.2503E-03 | 4.4047E-03 | -6.5667E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -58.4 | mm | 0.467 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -59.45 | mm | 0.476 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -73.37 | mm | 0.587 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 3, 4, 5
  are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated -59.2743): weak meniscus, radius rounding (-59.27 vs
  -58.40).
- **Doubtful value** `f_element4` (calculated -66.287): nearly afocal element, radius rounding
  (-66.3 vs -73.37).
