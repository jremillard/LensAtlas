# Zoom lens, 12 elements, 6.35 to 17.93 mm, f/3.59 to 3.79

- lens: US7068429B1/embodiment-11
- source: US7068429B1
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.35 to 17.93
- f_number: 3.59 to 3.79
- half_field_deg: 31.2 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 12 elements and 4 aspheric
surfaces. The focal length is 6.35 to 17.93 mm at f/3.59 to 3.79, with a half field of 31.2 to 10.9
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.35 | 3.59 | 31.2 | 1 | 10.16 | 5.31 | 1.8 | 0.015244 |
| 2 | 17.93 | 3.79 | 10.9 | 9.09 | 2.07 | 2.61 | 4.49 | 0.019365 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.6507 | 0.85 | 1.92286 / 20.9 | element 1 |
| 2 | 17.8286 | 2.18 | air |  |
| 3 | infinity | 11 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 2.5 | 1.72916 / 54.7 | element 2 |
| 6 | -33.2606 | 0.1 | air |  |
| 7 | 16.9131 | 2.59 | 1.72916 / 54.7 | element 3 |
| 8 | -175.0817 | d8 | air |  |
| 9 | -29.5927 | 0.65 | 1.72 / 42 | element 4 |
| 10 | 6.6302 | 1.3 | air |  |
| 11 | -18.0172 | 0.61 | 1.51742 / 52.4 | element 5 |
| 12 | 6.604 | 1.83 | 1.84666 / 23.8 | element 6 |
| 13 | 39.3823 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 5.9414 | 1.98 | 1.50842 / 56.4 | element 7, asphere |
| 16 | -20.0056 | 0.3 | air | asphere |
| 17 | 8.7845 | 0.6 | 1.84666 / 23.8 | element 8 |
| 18 | 6.03 | d18 | air |  |
| 19 | 6.7866 | 1.2 | 1.92286 / 18.9 | element 9 |
| 20 | 4.1816 | 2.56 | 1.48749 / 70.2 | element 10 |
| 21 | 23.7796 | d21 | air |  |
| 22 | 25.7877 | 1.51 | 1.48749 / 70.2 | element 11 |
| 23 | -24.7394 | 1.5 | air |  |
| 24 | -5.7231 | 0.8 | 1.56865 / 58.6 | element 12, asphere |
| 25 | -8.7162 | 2.56 | air | asphere |
| 26 | infinity | 1 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.43606 | -2.9137452E-04 | 2.838807E-06 | 6.039058E-07 | -5.0067059E-09 |
| 16 | -0.0014862 | 2.4237883E-04 | 7.5950315E-06 | 2.7867242E-07 | 1.0361911E-08 |
| 24 | -0.3524112 | -8.3957568E-05 | -1.551547E-06 | -1.3059649E-07 | 9.707939E-09 |
| 25 | -0.4335203 | 2.5267799E-04 | -2.9037997E-05 | 2.8311357E-07 | -2.4026743E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.35 | mm | 0.0254 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 17.93 | mm | 0.0717 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
