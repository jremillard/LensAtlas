# Camera lens, 6 elements, 13.82 mm, f/2.88

- lens: US12256135B2/example-1
- source: US12256135B2
- example: Example 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 13.82
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 6 elements and 6 aspheric surfaces. The focal length is 13.82 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.26 | 0.86 | 1.72916 / 54.7 | element 1 |
| 2 | 10.445 | 0.67 | air |  |
| 3 | infinity | 0.9 | air | stop |
| 4 | 6.769 | 1.21 | 1.90043 / 37.4 | element 2 |
| 5 | -17.277 | 0.5 | 1.74077 / 27.8 | element 3 |
| 6 | 5.222 | 1.38 | air |  |
| 7 | -17.501 | 0.71 | 1.6356 / 23.9 | element 4, asphere |
| 8 | -102.984 | 1.65 | air | asphere |
| 9 | -6.645 | 1.3 | 1.6356 / 23.9 | element 5, asphere |
| 10 | -6.698 | 0.36 | air | asphere |
| 11 | 5.559 | 1.95 | 1.535 / 56 | element 6, asphere |
| 12 | 7.159 | 4.830004 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 4.83637E-03 | -1.07563E-02 | 1.12736E-02 | -1.05029E-02 | 4.29894E-03 | -6.35129E-04 | 0 |
| 8 | 0 | -2.56213E-03 | 7.3084E-03 | -4.86845E-03 | -4.56636E-04 | 7.05515E-04 | -9.60399E-05 | 0 |
| 9 | 1.46022 | -1.55185E-02 | 3.50415E-02 | -1.27191E-02 | 2.52119E-04 | 8.2429E-04 | -1.67257E-04 | 0 |
| 10 | -1.25577 | -3.98973E-03 | 1.62098E-02 | -8.68766E-03 | 1.87296E-03 | -1.76229E-04 | 5.42303E-06 | 0 |
| 11 | -14.4696 | 3.44333E-03 | 7.50341E-03 | -6.75667E-03 | 1.221E-03 | 1.70998E-04 | -8.39694E-05 | 1.04779E-05 |
| 12 | -12.0114 | 2.3035E-03 | -8.25372E-03 | 7.76429E-03 | -4.7719E-03 | 1.58451E-03 | -2.89053E-04 | 2.76387E-05 |

| surface | A10 |
|---|---|
| 7 | 0 |
| 8 | 0 |
| 9 | 2.35759E-06 |
| 10 | -2.12988E-08 |
| 11 | -4.5857E-07 |
| 12 | -1.08364E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 13.82 | mm | 0.0553 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.83 | mm | 0.0193 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
