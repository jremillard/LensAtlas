# Camera lens, 8 elements, 25 mm, f/1.4

- lens: US11480762B2/table-4
- source: US11480762B2
- example: Table 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: 1.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by KYOCERA SOC CORPORATION from the patent "Short-wavelength infrared imaging lens and
imaging device including two lens groups of −+ refractive powers having seven lenses of −++−−++
refractive powers or eight lenses of −+++−−++ refractive powers". It has 8 elements with spherical
surfaces only. The focal length is 25 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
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
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 18.04 | mm | 0.0722 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 17.8081). The patent means something else, or the number was misread.
