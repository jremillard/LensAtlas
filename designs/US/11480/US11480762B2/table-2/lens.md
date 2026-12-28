# Infrared lens, 7 elements, 25.04 mm, f/1.4

- lens: US11480762B2/table-2
- source: US11480762B2
- example: Table 2, TABLE-US-00002 in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 25.04
- f_number: 1.4
- half_field_deg: 13.84
- wavelength_um: 0.9
- reading: program

## Description

An infrared lens by KYOCERA SOC CORPORATION from the patent "Short-wavelength infrared imaging lens
and imaging device including two lens groups of −+ refractive powers having seven lenses of −++−−++
refractive powers or eight lenses of −+++−−++ refractive powers". It has 7 elements with spherical
surfaces only. The focal length is 25.04 mm at f/1.4, with a half field of 13.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.9 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.911 | 2.3 | 1.49126 / 41.4 | element 1 |
| 2 | 20.531 | 10.25 | air |  |
| 3 | 35.884 | 6.5 | 1.86397 / 30.3 | element 2 |
| 4 | -60.357 | 0.5 | air |  |
| 5 | 20.897 | 7 | 1.73608 / 42.4 | element 3 |
| 6 | -194.71 | 3 | 1.8843 / 20.4 | element 4 |
| 7 | 23.39 | 3.16 | air |  |
| 8 | infinity | 2.26 | air | stop |
| 9 | -34.145 | 2 | 1.8843 / 20.4 | element 5 |
| 10 | 23.383 | 2.14 | air |  |
| 11 | 111.228 | 5 | 1.73608 / 42.4 | element 6 |
| 12 | -23.225 | 0.5 | air |  |
| 13 | 22.008 | 5 | 1.73608 / 42.4 | element 7 |
| 14 | 470.761 | 12.39 | air |  |
| 15 | infinity | 1 | 1.45175 / 23.6 |  |
| 16 | infinity | 2.5 | air |  |
| 17 | infinity | 0.5 | 1.45175 / 23.6 |  |
| 18 | infinity | 1.97 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25.04 | mm | 0.1 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 17.9 | mm | 0.0716 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, back
  focus, wavelength.
