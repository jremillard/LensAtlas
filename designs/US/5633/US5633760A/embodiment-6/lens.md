# Zoom lens, 7 elements, 28.382 to 54.881 mm, f/4.1 to 8

- lens: US5633760A/embodiment-6
- source: US5633760A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.382 to 54.881
- f_number: 4.1 to 8
- half_field_deg: 38.25 to 22.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 28.382 to 54.881 mm at f/4.1 to 8, with a half field of 38.25 to 22.1
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 28.3819 | 4.1 | 38.25 | 13.2903 | 6.72892 |
| 2 | 40.1872 | not given | not given | 7.2675 | 20.784934 |
| 3 | 54.8814 | 8 | 22.1 | 3.3906 | 38.280625 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.063 | 1.507 | 1.7424 / 49.4 | element 1 |
| 2 | 42.7585 | 5.0232 | air | asphere |
| 3 | 25.0281 | 4.1441 | 1.6727 / 32.2 | element 2 |
| 4 | -29.8529 | 0.7535 | air |  |
| 5 | -13.984 | 1.2558 | 1.72342 / 37.9 | element 3 |
| 6 | 14.381 | 3.0139 | 1.5168 / 64.1 | element 4 |
| 7 | -17.4678 | 0.1256 | air |  |
| 8 | 35.77 | 2.5116 | 1.48749 / 70.5 | element 5 |
| 9 | -15.556 | 1.5069 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -27.7559 | 3.3907 | 1.7424 / 49.4 | element 6, asphere |
| 12 | -20.4938 | 5.2744 | air |  |
| 13 | -10.6266 | 1.2558 | 1.62041 / 60.1 | element 7 |
| 14 | -74.4547 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 6.544 | 3.391E-05 | -1.54E-07 | 3.361E-09 | -2.976E-11 |
| 11 | 1.274 | 3.779E-05 | 1.243E-07 | -7.186E-10 | 2.901E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3819 | mm | 0.114 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 40.1872 | mm | 0.161 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 54.8814 | mm | 0.22 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
