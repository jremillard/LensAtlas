# Zoom lens, 8 elements, 4.65 to 13.52 mm, f/3.47 to 4.66

- lens: US8111467B2/embodiment-1
- source: US8111467B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.65 to 13.52
- f_number: 3.47 to 4.66
- half_field_deg: 35.64 to 12.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 8 elements
and 6 aspheric surfaces. The focal length is 4.65 to 13.52 mm at f/3.47 to 4.66, with a half field
of 35.64 to 12.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.65 | 3.47 | 35.64 | 0.35 | 3.871 | 5.086 | 6.483 |
| 2 | 7.81 | 3.97 | 21.12 | 2.236 | 1.985 | 3.033 | 8.536 |
| 3 | 13.52 | 4.66 | 12.42 | 3.87 | 0.35 | 1.021 | 10.548 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.991 | 0.52 | 1.92286 / 20.88 | element 1 |
| 2 | 8.288 | 1.155 | air |  |
| 3 | infinity | 5.9 | 1.7589 / 43.93 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 8.528 | 1.594 | 1.77377 / 47.17 | element 2, asphere |
| 6 | -15.074 | d6 | air | asphere |
| 7 | 25.8 | 0.38 | 1.83481 / 42.72 | element 3 |
| 8 | 4.616 | 0.779 | air |  |
| 9 | -5.502 | 0.33 | 1.7725 / 49.62 | element 4 |
| 10 | 9.595 | 0.754 | 1.94595 / 17.98 | element 5 |
| 11 | -65.051 | d11 | air |  |
| 12 | 6.541 | 1.078 | 1.4971 / 81.56 | element 6, asphere |
| 13 | -17.855 | 0.674 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 4.137 | 1.525 | 1.4971 / 81.56 | element 7, asphere |
| 16 | -12.618 | 0.48 | air | asphere |
| 17 | 5.146 | 0.4 | 1.94595 / 17.98 | element 8 |
| 18 | 3.166 | d18 | air |  |
| 19 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -3.18865E-04 | 2.18653E-05 | -1.79184E-06 | 1.20754E-07 |
| 6 | 0 | 2.81187E-05 | 3.29931E-05 | -2.77126E-06 | 1.61242E-07 |
| 12 | 0 | -4.77065E-04 | -2.29241E-04 | 6.68947E-05 | -8.32781E-06 |
| 13 | 0 | 4.95287E-04 | -2.40141E-04 | 6.73197E-05 | -8.10232E-06 |
| 15 | 0 | -1.27021E-03 | -2.48685E-04 | 5.54311E-05 | -8.25283E-06 |
| 16 | 0 | 1.41726E-03 | -2.22841E-04 | 4.9901E-05 | -7.9276E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.65 | mm | 0.0186 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.9 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 7.81 | mm | 0.0312 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.9 | mm | 0.051 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 13.52 | mm | 0.0541 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.9 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08111467-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 17: 1.94595 here, 1.92286 there.
- **Doubtful values:** the table gives other values than these: `bf_2` (calculated 0.841618), `f_3`
  (calculated 13.432), `bf_3` (calculated 0.817737). A number in the table or the printed value may
  be misprinted, or it is rounded differently.
