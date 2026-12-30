# Zoom lens, 5 elements, 5.23 to 14.6 mm, f/3.25 to 4.64

- lens: US6995925B2/embodiment-1
- source: US6995925B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.23 to 14.6
- f_number: 3.25 to 4.64
- half_field_deg: 33.6
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 5 elements and 4
aspheric surfaces. The focal length is 5.23 to 14.6 mm at f/3.25 to 4.64, with a half field of 33.6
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
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 |
|---|---|---|---|---|---|
| 1 | 5.23 | 3.25 | 33.6 | 26.01 | 0 |
| 2 | 14.6 | 4.64 | not given | 3.36 | 9.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 564 | 1.4 | 1.5108 / 55.9 | element 1, asphere |
| 2 | 4.61 | 4.14 | air | asphere |
| 3 | 9.199 | 2.38 | 1.7343 / 28.3 | element 2 |
| 4 | 13.48 | d4 | air |  |
| 5 | infinity | 0.88 | air | stop |
| 6 | 6.77 | 2.74 | 1.5108 / 55.9 | element 3, asphere |
| 7 | -55.2 | 1.57 | air | asphere |
| 8 | infinity | 1 | 1.83932 / 37.1 | element 4 |
| 9 | 5.8 | 3.07 | 1.48914 / 70.4 | element 5 |
| 10 | -8.946 | d10 | air |  |
| 11 | infinity | 1.75 | 1.51872 / 64.2 |  |
| 12 | infinity | 11.95 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.33 | 4.224E-05 | -5.674E-07 | 2.4E-09 |
| 2 | -1.31 | 8.976E-04 | 1.153E-06 | 0 |
| 6 | 0.19 | -1.135E-04 | -7.875E-07 | -2.9E-08 |
| 7 | -3.9 | 5.824E-04 | 3.645E-06 | 2.8E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.23 | mm | 0.0209 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 14.6 | mm | 0.0584 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 14.6727). The
  patent means something else, or the number was misread.
