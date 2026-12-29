# Camera lens, 11 elements, 29.012 mm

- lens: US5724192A/embodiment-1
- source: US5724192A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29.012
- f_number: not given
- half_field_deg: 36.61
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle zoom lens". It has
11 elements with spherical surfaces only. The focal length is 29.012 mm, with a half field of 36.61
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 36.61 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.814 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | -45.966 | 0.1 | air |  |
| 3 | 247.331 | 3.5 | 1.62041 / 60.34 | element 2 |
| 4 | -30.106 | 2.4 | air |  |
| 5 | -18.046 | 0.85 | 1.7859 / 43.93 | element 3 |
| 6 | 7.977 | 3.29 | 1.72825 / 28.32 | element 4 |
| 7 | -119.902 | 0.1 | air |  |
| 8 | 20.655 | 4.37 | 1.5168 / 64.2 | element 5 |
| 9 | -8.976 | 6.4 | 1.834 / 37.34 | element 6 |
| 10 | -13.847 | 0.1 | air |  |
| 11 | 34.184 | 2.5 | 1.5168 / 64.2 | element 7 |
| 12 | -12.808 | 0.8 | 1.84666 / 23.78 | element 8 |
| 13 | -33.35 | 1.2 | air |  |
| 14 | infinity | 9.5 | air | stop |
| 15 | 387.524 | 3.05 | 1.7552 / 27.53 | element 9 |
| 16 | -16.752 | 0.1 | air |  |
| 17 | -23.738 | 1 | 1.7725 / 49.62 | element 10 |
| 18 | 92.829 | 3.65 | air |  |
| 19 | -11.093 | 1.2 | 1.757 / 47.71 | element 11 |
| 20 | -382.204 | 8.519326 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29.012 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 14 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
