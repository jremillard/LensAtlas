# Zoom lens, 9 elements, 52.5 to 9.24 mm, f/2.33 to 1.63

- lens: US5543970A/embodiment-21
- source: US5543970A
- example: Embodiment 21, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 52.5 to 9.24
- f_number: 2.33 to 1.63
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements
and one aspheric surface. The focal length is 52.5 to 9.24 mm at f/2.33 to 1.63. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 2.33 | not given | 27.002 | 1.5 | 6 | 6 | 7.792307 |
| 2 | 20 | 1.63 | not given | 12.354 | 16.148 | 2.831 | 9.169 | 7.793701 |
| 3 | 9.24 | 1.63 | not given | 1 | 27.501 | 5.923 | 6.077 | 7.794075 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.373 | 1.4 | 1.84666 / 23.82 | element 1 |
| 2 | 20.225 | 1.5 | air |  |
| 3 | 21.797 | 5 | 1.713 / 53.93 | element 2 |
| 4 | -452.802 | d4 | air |  |
| 5 | 39.628 | 1 | 1.7725 / 49.77 | element 3 |
| 6 | 12.918 | 2.3 | air |  |
| 7 | -22.741 | 1 | 1.713 / 53.93 | element 4 |
| 8 | 15.777 | 1.6 | air |  |
| 9 | 20.289 | 2 | 1.84666 / 23.82 | element 5 |
| 10 | 182.158 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 25.108 | 3.1 | 1.713 / 53.93 | element 6 |
| 13 | -326.952 | 0.1 | air |  |
| 14 | 12.621 | 4 | 1.7725 / 49.77 | element 7 |
| 15 | 46.124 | 0.7 | air |  |
| 16 | -224.829 | 2.8 | 1.80518 / 25.43 | element 8 |
| 17 | 9.422 | 1.5 | air |  |
| 18 | 21.115 | 3.1 | 1.7725 / 49.77 | element 9 |
| 19 | -31.457 | d19 | air | asphere |
| 20 | infinity | 4 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | 9.9482E-06 | 3.5011E-07 | -2.573E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | lens table of Embodiment 21 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 21 in text.md |
| f_3 | focal length | position 3 | 9.24 | mm | 0.037 | printed | lens table of Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the text prints A4 as 0.99482 x 10^5. It is read as 0.99482 x 10^-5, which gives a sharp
  focus at all positions.
