# Infrared lens, 8 elements, 25 mm, f/1.4

- lens: US11480762B2/table-6
- source: US11480762B2
- example: Table 6, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 8
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.4
- half_field_deg: 13.86
- wavelength_um: 0.9
- reading: program

## Description

An infrared lens by KYOCERA SOC CORPORATION from the patent "Short-wavelength infrared imaging lens
and imaging device including two lens groups of −+ refractive powers having seven lenses of −++−−++
refractive powers or eight lenses of −+++−−++ refractive powers". It has 8 elements with spherical
surfaces only. The focal length is 25 mm at f/1.4, with a half field of 13.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.9 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.855 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.847 | 2 | 1.73608 / 42.4 | element 1 |
| 2 | 33.615 | 9.84 | air |  |
| 3 | -179.533 | 4 | 1.73608 / 42.4 | element 2 |
| 4 | -41.925 | 1.66 | air |  |
| 5 | 32.476 | 7 | 1.82807 / 30 | element 3 |
| 6 | -137.793 | 0.5 | air |  |
| 7 | 19.667 | 6.26 | 1.73608 / 42.4 | element 4 |
| 8 | 375.032 | 3 | 1.8843 / 20.4 | element 5 |
| 9 | 16.055 | 3.33 | air |  |
| 10 | infinity | 2.04 | air | stop |
| 11 | -29.993 | 2 | 1.8843 / 20.4 | element 6 |
| 12 | 25.595 | 1.85 | air |  |
| 13 | 75.691 | 5 | 1.73608 / 42.4 | element 7 |
| 14 | -25.1 | 1 | air |  |
| 15 | 24.862 | 5 | 1.73608 / 42.4 | element 8 |
| 16 | -262.584 | 12.5 | air |  |
| 17 | infinity | 1 | 1.45175 / 23.6 |  |
| 18 | infinity | 2.5 | air |  |
| 19 | infinity | 0.5 | 1.45175 / 23.6 |  |
| 20 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 18.04 | mm | 0.0722 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  back focus, wavelength.
