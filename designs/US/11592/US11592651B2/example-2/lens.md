# Zoom lens, 13 elements, 14.43 to 29.11 mm, f/4.1

- lens: US11592651B2/example-2
- source: US11592651B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.43 to 29.11
- f_number: 4.1
- half_field_deg: 57.34 to 35.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Zoom optical system, optical apparatus and method
for manufacturing the zoom optical system". It has 13 elements and 4 aspheric surfaces. The focal
length is 14.43 to 29.11 mm at f/4.1, with a half field of 57.34 to 35.31 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.43 | 4.1 | 57.34 | 28.929 | 12.659 | 2.011 | 3.914 | 25.977155 |
| 2 | 20.01 | 4.1 | 47.36 | 13.211 | 11.234 | 3.965 | 3.385 | 31.497604 |
| 3 | 29.11 | 4.1 | 35.31 | 1.599 | 8.667 | 6.046 | 3.871 | 40.267753 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.1205 | 3 | 1.6937 / 53.31 | element 1 |
| 2 | 14.1427 | 7.068 | air | asphere |
| 3 | 35.0031 | 2.955 | 1.76546 / 46.77 | element 2 |
| 4 | 23.3241 | 7.971 | air | asphere |
| 5 | -137.4891 | 1.847 | 1.8042 / 46.5 | element 3 |
| 6 | 56.8521 | 0.1 | air |  |
| 7 | 33.728 | 5 | 2.001 / 29.13 | element 4 |
| 8 | 203.4535 | d8 | air |  |
| 9 | 54.1078 | 3 | 1.53768 / 54.24 | element 5 |
| 10 | -96.4403 | 0.1 | air |  |
| 11 | 32.3353 | 1.5 | 1.74397 / 44.85 | element 6 |
| 12 | 13.1178 | 4 | 1.51225 / 58.1 | element 7 |
| 13 | -480.9988 | 2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 38.436 | 2 | 1.883 / 40.66 | element 8 |
| 16 | 15.3866 | 3.5 | 1.49003 / 68.87 | element 9 |
| 17 | -200.1513 | 0 | air |  |
| 18 | 52.6956 | 3 | 1.55332 / 71.68 | element 10 |
| 19 | -98.9966 | 0 | air | asphere |
| 20 | 165.5106 | 3 | 1.49782 / 82.57 | element 11 |
| 21 | -36.8933 | d21 | air |  |
| 22 | 620.1856 | 1.5 | 1.883 / 40.66 | element 12 |
| 23 | 30.8035 | d23 | air |  |
| 24 | -108.1702 | 3 | 1.48743 / 70.35 | element 13 |
| 25 | -36.5797 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | -1.19107E-05 | 1.6958E-08 | -1.21696E-10 | 2.63314E-13 | 0 |
| 4 | -1 | 3.86364E-05 | 4.04048E-08 | 4.14632E-11 | 1.08673E-12 | -3.5092E-15 |
| 19 | 0 | -1.57314E-05 | -5.85331E-08 | -1.51543E-10 | -1.9025E-12 | 0 |
| 25 | -1 | 2.59736E-05 | 1.09567E-08 | 4.63419E-10 | -1.35618E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.43 | mm | 0.0577 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 25.978 | mm | 0.104 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 57.34 deg, position 1 | 21.7 | mm | 0.434 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 20.01 | mm | 0.08 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.499 | mm | 0.126 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 29.11 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.27 | mm | 0.161 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 20.1068). The
  patent means something else, or the number was misread.
