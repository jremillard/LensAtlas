# Infrared lens, 5 elements, 3.57 mm, f/1.2

- lens: US11899172B2/embodiment-2
- source: US11899172B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 3.57
- f_number: 1.2
- half_field_deg: 37.7
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly
including five lenses +−++−, −++−, −−++−, +−+++, +++−+, +−+−+, +−+−−, or −++−+ of refractive powers,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.57 mm at f/1.2, with a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.588 | 0.3 | 1.65 / 18.4 | element 1, asphere |
| 2 | -2.9 | 0.504 | air | asphere |
| 3 | infinity | -0.474 | air | stop |
| 4 | 1.845 | 0.734 | 1.65 / 18.4 | element 2, asphere |
| 5 | 1.98 | 0.334 | air | asphere |
| 6 | infinity | 0.263 | air |  |
| 7 | 4.928 | 0.868 | 1.7 / 29.2 | element 3, asphere |
| 8 | -5.638 | 0.948 | air | asphere |
| 9 | -1.569 | 0.4 | 1.65 / 18.4 | element 4, asphere |
| 10 | -1.371 | 0.118 | air | asphere |
| 11 | 3.391 | 0.744 | 1.65 / 18.4 | element 5, asphere |
| 12 | 1.732 | 0.7 | air | asphere |
| 13 | infinity | 0.11 | 1.508 / 64.2 |  |
| 14 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2471 | 1.3691E-01 | -9.7702E-02 | 6.2251E-02 | -2.3718E-02 | 5.2191E-03 | -5.9319E-04 | 2.5468E-05 |
| 2 | -0.82171 | 7.946E-02 | 2.4789E-02 | -1.1887E-01 | 1.7354E-01 | -1.3841E-01 | 6.7552E-02 | -2.0171E-02 |
| 4 | -1.6427 | -6.7591E-02 | 7.8965E-02 | -7.605E-02 | 5.2628E-02 | -2.2919E-02 | 5.5392E-03 | -5.751E-04 |
| 5 | -8.6623 | 3.4244E-02 | -5.5644E-02 | 4.3159E-02 | -2.4652E-02 | 8.626E-03 | -1.6769E-03 | 1.3168E-04 |
| 7 | 0 | -1.9531E-02 | 1.6006E-03 | -7.999E-03 | 1.4719E-03 | 3.629E-04 | -3.6327E-04 | 7.4482E-05 |
| 8 | 1.5117 | -6.7892E-03 | -1.9515E-02 | 1.5772E-02 | -1.1611E-02 | 5.1362E-03 | -1.2136E-03 | 1.1935E-04 |
| 9 | -2.3326 | -4.4642E-02 | 8.0237E-02 | -1.5838E-01 | 1.7578E-01 | -8.9066E-02 | 1.7328E-02 | 1.6962E-03 |
| 10 | -1.159 | 1.3452E-02 | 7.0582E-02 | -1.2842E-01 | 1.2463E-01 | -6.0157E-02 | 1.5691E-02 | -2.2393E-03 |
| 11 | 0.1438 | -1.2449E-01 | 9.386E-02 | -7.8661E-02 | 4.7737E-02 | -1.9347E-02 | 5.1077E-03 | -8.3967E-04 |
| 12 | -0.74149 | -1.8477E-01 | 1.145E-01 | -6.3694E-02 | 2.5349E-02 | -6.9154E-03 | 1.2487E-03 | -1.4191E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 3.4016E-03 | -2.4852E-04 |
| 4 | 7.261E-07 | 0 |
| 5 | 0 | 0 |
| 7 | 1.1141E-06 | 0 |
| 8 | 0 | 0 |
| 9 | -1.1934E-03 | 1.3219E-04 |
| 10 | 1.5525E-04 | -2.9397E-06 |
| 11 | 7.7779E-05 | -3.0914E-06 |
| 12 | 9.1484E-06 | -2.5374E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -59.48 | mm | 0.476 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.26 | mm | 0.106 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.89 | mm | 0.0311 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.32 | mm | 0.0746 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.61 | mm | 0.0529 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
