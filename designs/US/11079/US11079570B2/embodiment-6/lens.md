# Infrared lens, 4 elements, 5.57 mm, f/1.65

- lens: US11079570B2/embodiment-6
- source: US11079570B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 5.57
- f_number: 1.65
- half_field_deg: 14.6
- wavelength_um: 1.33
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly
and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length is 5.57 mm at
f/1.65, with a half field of 14.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 1.33 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.775 | air | stop |
| 2 | 1.662 | 0.784 | 1.61 / 23.5 | element 1, asphere |
| 3 | 1.367 | 0.054 | air | asphere |
| 4 | 1.32 | 0.537 | 1.61 / 23.5 | element 2, asphere |
| 5 | 3.859 | 0.487 | air | asphere |
| 6 | infinity | 0.718 | air |  |
| 7 | -1.307 | 0.2 | 1.633 / 19.4 | element 3, asphere |
| 8 | -1.383 | 0.305 | air | asphere |
| 9 | -1.322 | 0.28 | 1.633 / 19.4 | element 4, asphere |
| 10 | -2.841 | 0.5 | air | asphere |
| 11 | infinity | 0.21 | 1.504 / 64.2 |  |
| 12 | infinity | 0.827 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.6344 | 8.2353E-02 | -2.2387E-04 | -3.4019E-02 | 2.8375E-02 | -1.0305E-02 | 1.3408E-03 | 0 |
| 3 | -2.5173 | -8.5493E-01 | 1.3464E+00 | -1.0267E+00 | 4.202E-01 | -8.9949E-02 | 7.9818E-03 | 0 |
| 4 | -0.73954 | -9.3801E-01 | 1.4141E+00 | -1.0051E+00 | 3.7213E-01 | -6.85E-02 | 4.9242E-03 | 0 |
| 5 | 2.428 | -5.5044E-02 | 1.4906E-01 | -2.356E-02 | -6.9999E-02 | 3.7444E-02 | -5.6053E-03 | 0 |
| 7 | -3.103 | 3.829E-01 | 1.9577E-01 | -3.0269E+00 | 7.3493E+00 | -1.0177E+01 | 7.3762E+00 | -2.0845E+00 |
| 8 | -3.859 | 5.4146E-01 | 2.5192E-01 | -2.4223E+00 | 3.9672E+00 | -4.2152E+00 | 2.665E+00 | -6.7511E-01 |
| 9 | -90 | -9.7866E-01 | 6.1472E+00 | -2.11E+01 | 4.1615E+01 | -4.7787E+01 | 2.851E+01 | -6.7227E+00 |
| 10 | -66.243 | -1.4566E-02 | 1.3471E-02 | -1.2264E-01 | -1.67E-02 | 7.1633E-02 | -2.9283E-02 | 7.7486E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1346.37 | mm | 10.8 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1569.41 | mm | 12.6 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.21 | mm | 0.0337 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated 1822.63): printed 1346.37, table gives 1822.63; nearly
  afocal element, extremely sensitive to the rounding of the radii.
- **Doubtful value** `f_element3` (calculated 1871.25): printed 1569.41, table gives 1871.25; nearly
  afocal element, extremely sensitive to the rounding of the radii.
