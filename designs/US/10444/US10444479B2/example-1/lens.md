# Camera lens, 23 elements, 17.5 mm, f/2.76

- lens: US10444479B2/example-1
- source: US10444479B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 23
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.5
- f_number: 2.76
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 23
elements with spherical surfaces only. The focal length is 17.5 mm at f/2.76, with a half field of
41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.61541 | 2.3 | 1.91082 / 35.25 | element 1 |
| 2 | 33.564 | 14.241 | air |  |
| 3 | -201.16388 | 2.2 | 1.91082 / 35.25 | element 2 |
| 4 | 83.56609 | 13.942 | air |  |
| 5 | 66.02817 | 4.001 | 1.89286 / 20.36 | element 3 |
| 6 | 111.80779 | 5.602 | air |  |
| 7 | 6242.39464 | 5.501 | 1.49905 / 81.2 | element 4 |
| 8 | -111.12186 | 6.951 | air |  |
| 9 | 223.47999 | 2.201 | 1.71271 / 29.49 | element 5 |
| 10 | 41.84117 | 13.12 | 1.51009 / 80.28 | element 6 |
| 11 | -90.92667 | 0.12 | air |  |
| 12 | 79.47859 | 4.563 | 1.79501 / 48.84 | element 7 |
| 13 | -1359.26065 | 1.016 | air |  |
| 14 | 120.22965 | 3.201 | 1.54062 / 75.66 | element 8 |
| 15 | -224.71075 | 1.011 | air |  |
| 16 | 62.29998 | 1.2 | 1.90557 / 37.44 | element 9 |
| 17 | 27.32275 | 6.578 | air |  |
| 18 | -44.44453 | 1.2 | 1.43875 / 94.66 | element 10 |
| 19 | 32.09475 | 1.969 | air |  |
| 20 | 33.98298 | 5.61 | 1.5927 / 35.31 | element 11 |
| 21 | -47.06984 | 1.051 | 1.59282 / 68.62 | element 12 |
| 22 | -648.86171 | 18.669 | air |  |
| 23 | -28.53792 | 1.051 | 1.59282 / 68.62 | element 13 |
| 24 | 118.86777 | 2.11 | 1.5927 / 35.31 | element 14 |
| 25 | -171.82898 | 21.186 | air |  |
| 26 | infinity | 2.002 | air | stop |
| 27 | 132.72242 | 3.001 | 1.84667 / 23.83 | element 15 |
| 28 | -95.06119 | 0.281 | air |  |
| 29 | 33.33355 | 7.711 | 1.497 / 81.54 | element 16 |
| 30 | -31.54574 | 1.1 | 1.9536 / 32.33 | element 17 |
| 31 | 992.70252 | 8.959 | air |  |
| 32 | 113.15719 | 4.201 | 1.76358 / 34.78 | element 18 |
| 33 | -50.42003 | 1 | air |  |
| 34 | 43.86121 | 1.112 | 1.95214 / 32.49 | element 19 |
| 35 | 18.65089 | 5.822 | 1.73743 / 54.31 | element 20 |
| 36 | 121.45114 | 0.343 | air |  |
| 37 | 37.38582 | 11.684 | 1.43875 / 94.66 | element 21 |
| 38 | -24.7063 | 1.731 | 2.001 / 29.13 | element 22 |
| 39 | 24.53164 | 11.188 | air |  |
| 40 | 36.16766 | 6.48 | 1.51138 / 64.37 | element 23 |
| 41 | -62.86268 | 0 | air |  |
| 42 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 43 | infinity | 20.266 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.5 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
