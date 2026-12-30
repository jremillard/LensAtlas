# Zoom lens, 13 elements, 16.48 to 33.95 mm, f/4.07 to 4.09

- lens: US9817218B2/embodiment-1
- source: US9817218B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 4.07 to 4.09
- half_field_deg: 54.04 to 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "Zoom lens and imaging apparatus". It has 13
elements and 8 aspheric surfaces. The focal length is 16.48 to 33.95 mm at f/4.07 to 4.09, with a
half field of 54.04 to 31.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 4.07 | 54.04 | 36.4 | 5.491 | 2.3 | 25.916871 |
| 2 | 24.07 | 4.08 | 41.55 | 16.337 | 5.3 | 2.491 | 33.963515 |
| 3 | 33.95 | 4.09 | 31.8 | 3.395 | 4.703 | 3.087 | 43.800315 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1500 | 2.8 | 1.77173 / 49.2 | element 1, asphere |
| 2 | 22.17 | 7.193 | air | asphere |
| 3 | 57.806 | 1.3 | 1.83945 / 42.7 | element 2 |
| 4 | 25.233 | 0.15 | 1.53699 / 41.7 | element 3 |
| 5 | 28.164 | 9.466 | air | asphere |
| 6 | -63.675 | 1.7 | 1.80831 / 46.5 | element 4 |
| 7 | -275.715 | 0.5 | air |  |
| 8 | 64.87 | 4.067 | 2.00912 / 29.1 | element 5 |
| 9 | -187.494 | d9 | air |  |
| 10 | -119.397 | 1.7 | 1.57124 / 56 | element 6 |
| 11 | -49.774 | 0.9 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 24.504 | 2.8 | 1.74688 / 49.3 | element 7, asphere |
| 14 | 14.347 | 5.485 | 1.49845 / 81.5 | element 8 |
| 15 | 188.879 | d15 | air |  |
| 16 | 46.745 | 3.5 | 1.48914 / 70.3 | element 9, asphere |
| 17 | -51.179 | d17 | air | asphere |
| 18 | 91.996 | 1.113 | 1.80831 / 46.5 | element 10 |
| 19 | 14.264 | 3.433 | 1.49845 / 81.6 | element 11 |
| 20 | 28.727 | 0.85 | air |  |
| 21 | 20.48 | 6.509 | 1.49845 / 81.6 | element 12 |
| 22 | -23.194 | 3.411 | air |  |
| 23 | -46.43 | 1.68 | 1.77767 / 47.1 | element 13, asphere |
| 24 | 55 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 1.5215E-05 | -2.422E-08 | 2.8219E-11 | -1.956E-14 | 5.59E-18 |
| 2 | -0.8006 | 5.8285E-06 | 2.3793E-08 | -4.9708E-11 | 1.1524E-13 | 0 |
| 5 | -0.7179 | 2.1334E-05 | 1.2458E-08 | -1.68E-10 | 4.0809E-13 | -5.8401E-16 |
| 13 | 0 | -8.6923E-06 | -2.5058E-08 | 1.166E-10 | -5.788E-13 | 0 |
| 16 | 0 | 1.0633E-05 | -3.648E-08 | 8.8691E-10 | -1.1156E-11 | 0 |
| 17 | 0 | -1.0859E-06 | -7.5619E-08 | 8.8706E-10 | -1.1124E-11 | 0 |
| 23 | 0 | 2.1652E-05 | -5.8231E-07 | 2.9815E-09 | -1.2507E-11 | 0 |
| 24 | 0 | 6.1977E-05 | -4.6543E-07 | 2.6378E-09 | -7.1537E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 24.07 | mm | 0.0963 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 34.1001). The
  patent means something else, or the number was misread.
