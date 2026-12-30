# Zoom lens, 6 elements, 5.1 to 14.2 mm, f/3.5 to 5.1

- lens: US6995925B2/embodiment-5
- source: US6995925B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.1 to 14.2
- f_number: 3.5 to 5.1
- half_field_deg: 36.5
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 5.1 to 14.2 mm at f/3.5 to 5.1, with a half field of 36.5
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 |
|---|---|---|---|---|---|
| 1 | 5.1 | 3.5 | 36.5 | 23.1 | 7.05 |
| 2 | 14.2 | 5.1 | not given | 2.86 | 16.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -356.532 | 1.27 | 1.51063 / 56.4 | element 1, asphere |
| 2 | 4.47 | 4.4 | air | asphere |
| 3 | 9.123 | 2.64 | 1.74707 / 27.7 | element 2 |
| 4 | 12.68 | d4 | air |  |
| 5 | infinity | 1.27 | air | stop |
| 6 | 6.936 | 2.96 | 1.51063 / 56.4 | element 3, asphere |
| 7 | -20.879 | 1.59 | air | asphere |
| 8 | -124.274 | 1.06 | 1.83932 / 37.1 | element 4 |
| 9 | 5.744 | 3.08 | 1.48914 / 70.4 | element 5 |
| 10 | -8.34 | 1.54 | air |  |
| 11 | -18.179 | 1.06 | 1.49227 / 57.5 | element 6 |
| 12 | -27.154 | d12 | air |  |
| 13 | infinity | 1.3 | 1.51872 / 64.2 |  |
| 14 | infinity | 2.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.3285 | 6.666E-05 | -6.76E-07 | 2.231E-09 | 1.543E-12 |
| 2 | -1.4108 | 1.131E-03 | 1.185E-06 | 1.4E-10 | 8.257E-15 |
| 6 | 0.2904 | -2.589E-04 | -6.511E-07 | -2.562E-08 | 2.008E-10 |
| 7 | -4.1702 | 4.89E-04 | 3.293E-06 | 2.462E-08 | 3.257E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 14.2 | mm | 0.0568 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 14.2697). The
  patent means something else, or the number was misread.
- The last column of the aspheric table is labelled "A410". It is A10.
