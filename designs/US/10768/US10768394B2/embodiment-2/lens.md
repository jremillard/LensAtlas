# Infrared lens, 4 elements, 1.77 mm, f/2.4

- lens: US10768394B2/embodiment-2
- source: US10768394B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 1.77
- f_number: 2.4
- half_field_deg: 40.3
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.77 mm at f/2.4, with a half field of 40.3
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
- Half field: 40.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.106 | air | stop |
| 2 | -0.743 | 0.258 | 1.536 / 56.1 | element 1, asphere |
| 3 | -0.721 | 0.02 | air | asphere |
| 4 | -4.722 | 0.465 | 1.535 / 56 | element 2, asphere |
| 5 | -165.404 | 0.466 | air | asphere |
| 6 | 2.176 | 1.073 | 1.535 / 56 | element 3, asphere |
| 7 | -0.792 | 0.382 | air | asphere |
| 8 | -0.444 | 0.663 | 1.641 / 19.5 | element 4, asphere |
| 9 | -0.708 | 1.028 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.9064 | 7.6687E-01 | -2.0549E+00 | 5.1191E+00 | -1.7353E+00 | 0 | 0 | 0 |
| 3 | 0.13395 | 1.3211E+00 | -1.0519E+00 | -6.5383E-01 | 2.1768E+01 | 0 | 0 | 0 |
| 4 | 40.453 | -7.488E-01 | 5.3914E-01 | -6.6464E+00 | 2.0922E+01 | 1.0879E+00 | 0 | 0 |
| 5 | 36.754 | -1.4123E+00 | 2.7207E+00 | -8.0971E+00 | 1.7277E+01 | -2.2501E+01 | 1.3091E+01 | 0 |
| 6 | -2.6001 | -3.843E-01 | -4.6968E-02 | -8.0994E-02 | -4.3946E-01 | 1.0367E+00 | -4.5248E-01 | 0 |
| 7 | -0.89424 | 4.0381E-01 | -8.2229E-01 | 8.2164E-01 | -4.7579E-01 | 1.1659E-01 | 1.0679E-02 | 0 |
| 8 | -2.1969 | -2.6884E-02 | -2.8301E-01 | 6.1671E-01 | -4.4992E-01 | 1.5039E-01 | -1.9699E-02 | 0 |
| 9 | -2.1112 | 2.1469E-02 | -1.1032E-01 | 1.1482E-01 | -5.2335E-02 | 7.6263E-03 | 2.002E-03 | -6.1907E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.93 | mm | 0.0714 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.09 | mm | 0.0727 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.24 | mm | 0.00992 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -83.93 | mm | 0.671 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element4` (calculated -97.6533): nearly afocal element, printed radii are
  too coarse (-97.6 vs -83.93).
