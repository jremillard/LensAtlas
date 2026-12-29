# Zoom lens, 11 elements, 29.012 to 86.971 mm, f/3.8 to 10.25

- lens: US5724192A/embodiment-1
- source: US5724192A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.012 to 86.971
- f_number: 3.8 to 10.25
- half_field_deg: 36.61 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle zoom lens". It has 11
elements with spherical surfaces only. The focal length is 29.012 to 86.971 mm at f/3.8 to 10.25,
with a half field of 36.61 to 13.8 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 29.012 | 3.8 | 36.61 | 2.4 | 9.5 | 8.519326 |
| 2 | 86.971 | 10.25 | 13.8 | 10.35 | 1.56 | 54.07398 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.814 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | -45.966 | 0.1 | air |  |
| 3 | 247.331 | 3.5 | 1.62041 / 60.34 | element 2 |
| 4 | -30.106 | d4 | air |  |
| 5 | -18.046 | 0.85 | 1.7859 / 43.93 | element 3 |
| 6 | 7.977 | 3.29 | 1.72825 / 28.32 | element 4 |
| 7 | -119.902 | 0.1 | air |  |
| 8 | 20.655 | 4.37 | 1.5168 / 64.2 | element 5 |
| 9 | -8.976 | 6.4 | 1.834 / 37.34 | element 6 |
| 10 | -13.847 | 0.1 | air |  |
| 11 | 34.184 | 2.5 | 1.5168 / 64.2 | element 7 |
| 12 | -12.808 | 0.8 | 1.84666 / 23.78 | element 8 |
| 13 | -33.35 | 1.2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 387.524 | 3.05 | 1.7552 / 27.53 | element 9 |
| 16 | -16.752 | 0.1 | air |  |
| 17 | -23.738 | 1 | 1.7725 / 49.62 | element 10 |
| 18 | 92.829 | 3.65 | air |  |
| 19 | -11.093 | 1.2 | 1.757 / 47.71 | element 11 |
| 20 | -382.204 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.012 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 86.971 | mm | 0.348 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 54.076 | mm | 0.216 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
