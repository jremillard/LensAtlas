# Infrared lens, 8 elements, 25 mm, f/1.4

- lens: US11480762B2/table-4
- source: US11480762B2
- example: Table 4, TABLE-US-00004 in text.md
- type: infrared lens
- elements: 8
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.4
- half_field_deg: 14.24
- wavelength_um: 0.9
- reading: program

## Description

An infrared lens by KYOCERA SOC CORPORATION from the patent "Short-wavelength infrared imaging lens
and imaging device including two lens groups of −+ refractive powers having seven lenses of −++−−++
refractive powers or eight lenses of −+++−−++ refractive powers". It has 8 elements with spherical
surfaces only. The focal length is 25 mm at f/1.4, with a half field of 14.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.9 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -186.573 | 2 | 1.73608 / 42.4 | element 1 |
| 2 | 26.486 | 13.13 | air |  |
| 3 | 75.241 | 4.74 | 1.73608 / 42.4 | element 2 |
| 4 | -101.659 | 0.5 | air |  |
| 5 | 37.021 | 5.36 | 1.82807 / 30 | element 3 |
| 6 | -186.219 | 0.5 | air |  |
| 7 | 19.266 | 6.08 | 1.73608 / 42.4 | element 4 |
| 8 | 154.793 | 3 | 1.8843 / 20.4 | element 5 |
| 9 | 14.729 | 4.28 | air |  |
| 10 | infinity | 2.11 | air | stop |
| 11 | -34.878 | 2 | 1.8843 / 20.4 | element 6 |
| 12 | 24.711 | 1.96 | air |  |
| 13 | 75.789 | 4.29 | 1.73608 / 42.4 | element 7 |
| 14 | -25.811 | 0.43 | air |  |
| 15 | 23.458 | 4.37 | 1.73608 / 42.4 | element 8 |
| 16 | -391.973 | 12.27 | air |  |
| 17 | infinity | 1 | 1.45175 / 23.6 |  |
| 18 | infinity | 2.5 | air |  |
| 19 | infinity | 0.5 | 1.45175 / 23.6 |  |
| 20 | infinity | 1.98 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.79 | mm | 0.0712 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, back
  focus, wavelength.
