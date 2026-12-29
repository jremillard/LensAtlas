# Zoom lens, 11 elements, 4.8 to 15.5 mm, f/2.83 to 3.01

- lens: US6721106B2/example-5
- source: US6721106B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 15.5
- f_number: 2.83 to 3.01
- half_field_deg: 36.3 to 11.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 11 elements and 5
aspheric surfaces. The focal length is 4.8 to 15.5 mm at f/2.83 to 3.01, with a half field of 36.3
to 11.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d17 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.83 | 36.3 | 2.43 | 11.584 | 1.18 | 1.609 | 1.197373 |
| 2 | 9.7 | 2.85 | 18.4 | 5.01 | 3.183 | 7.784 | 0.825 | 1.195097 |
| 3 | 15.5 | 3.01 | 11.75 | 4.866 | 1 | 13.237 | 0.7 | 0.331597 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.104 | 0.8 | 1.7433 / 49.22 | element 1 |
| 2 | 6.378 | 2.3 | air |  |
| 3 | 14.802 | 1.8 | 1.522 / 52.2 | element 2, asphere |
| 4 | 20.396 | d4 | air | asphere |
| 5 | -20 | 0.8 | 1.63854 / 55.45 | element 3 |
| 6 | 9.907 | 0.8 | air |  |
| 7 | 10.952 | 1.5 | 1.84666 / 23.78 | element 4 |
| 8 | 27.854 | d8 | air |  |
| 9 | infinity | 0.6 | air | stop |
| 10 | 16.003 | 1.787 | 1.7725 / 49.77 | element 5 |
| 11 | -34.803 | 0.1 | air |  |
| 12 | 6.218 | 2.784 | 1.7545 / 51.57 | element 6 |
| 13 | -93.239 | 0.01 | 1.514 / 42.83 | element 7 |
| 14 | -93.241 | 0.7 | 1.84666 / 23.78 | element 8 |
| 15 | 5.71 | 1.002 | air |  |
| 16 | 11.201 | 1.5 | 1.522 / 52.2 | element 9 |
| 17 | 16.808 | d17 | air | asphere |
| 18 | -50 | 1 | 1.5834 / 30.23 | element 10, asphere |
| 19 | -55.066 | 0.515 | air | asphere |
| 20 | 37.772 | 1.5 | 1.7859 / 43.93 | element 11 |
| 21 | -20.359 | d21 | air |  |
| 22 | infinity | 2 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -6.8378E-05 | 9.1459E-06 | -1.7059E-07 |
| 4 | 0 | -3.0623E-04 | 7.7956E-06 | -2.6508E-07 |
| 17 | 0 | 1.5313E-03 | 4.836E-05 | 3.3469E-06 |
| 18 | 0 | 3.3814E-03 | -1.2472E-04 | 4.5839E-06 |
| 19 | 0 | 3.9759E-03 | -1.237E-04 | 4.7201E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.7 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 15.5 | mm | 0.062 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 14.3621). The
  patent means something else, or the number was misread.
