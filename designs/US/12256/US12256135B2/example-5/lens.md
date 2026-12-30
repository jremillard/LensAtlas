# Camera lens, 7 elements, 10.39 mm, f/2.55

- lens: US12256135B2/example-5
- source: US12256135B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.39
- f_number: 2.55
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 7 elements and 6 aspheric surfaces. The focal length is 10.39 mm at f/2.55.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.704 | 0.29 | 1.5927 / 35.3 | element 1 |
| 2 | 4.905 | 0.08 | air |  |
| 3 | 5.13 | 1.22 | 1.91082 / 35.2 | element 2 |
| 4 | -29.778 | 0.32 | air |  |
| 5 | infinity | 0.92 | air | stop |
| 6 | 5.703 | 1.26 | 1.8707 / 40.7 | element 3 |
| 7 | -8.099 | 0.18 | 1.76182 / 26.5 | element 4 |
| 8 | 5.381 | 0.68 | air |  |
| 9 | -21.874 | 0.63 | 1.535 / 56 | element 5, asphere |
| 10 | -135.199 | 1.97 | air | asphere |
| 11 | -5.817 | 1.59 | 1.535 / 56 | element 6, asphere |
| 12 | -5.05 | 0.18 | air | asphere |
| 13 | 6.415 | 1.77 | 1.535 / 56 | element 7, asphere |
| 14 | 8.812 | 4.558337 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 1.02926E-02 | -2.23331E-02 | 2.1097E-02 | -1.37107E-02 | 4.33469E-03 | -4.99539E-04 | 0 |
| 10 | 0 | 1.01369E-02 | -1.34981E-02 | 1.34718E-02 | -8.17785E-03 | 2.44157E-03 | -2.49052E-04 | 0 |
| 11 | -34.4235 | 3.6509E-04 | -1.31612E-02 | 1.47395E-02 | -6.61143E-03 | 1.44729E-03 | -1.37858E-04 | 0 |
| 12 | -3.08794 | 4.54234E-02 | -4.69366E-02 | 2.71741E-02 | -9.52789E-03 | 1.88545E-03 | -1.71551E-04 | 0 |
| 13 | -47.2297 | 5.57242E-02 | -3.62984E-02 | 1.28857E-02 | -3.40402E-03 | 6.48527E-04 | -8.43606E-05 | 6.89276E-06 |
| 14 | -19.8741 | 1.69037E-02 | -2.10859E-02 | 1.31038E-02 | -5.43361E-03 | 1.3877E-03 | -2.11629E-04 | 1.7676E-05 |

| surface | A10 |
|---|---|
| 9 | 0 |
| 10 | 0 |
| 11 | 6.72689E-07 |
| 12 | 7.65261E-07 |
| 13 | -2.63594E-07 |
| 14 | -6.17168E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.39 | mm | 0.0416 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.54 | mm | 0.0182 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 4.55834). The
  patent means something else, or the number was misread.
