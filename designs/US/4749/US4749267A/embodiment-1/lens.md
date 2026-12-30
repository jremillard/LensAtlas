# Zoom lens, 12 elements, 14 to 42 mm, f/2

- lens: US4749267A/embodiment-1
- source: US4749267A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 42
- f_number: 2
- half_field_deg: 22.5 to 7.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio zoom lens system". It
has 12 elements and one aspheric surface. The focal length is 14 to 42 mm at f/2, with a half field
of 22.5 to 7.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 14 | 2 | 22.5 | 0.6005 | 12.2489 | 7.5084 | 23.301427 |
| 2 | not given | 2 | not given | 9.324 | 3.639 | 7.393 | 23.301636 |
| 3 | 42 | 2 | 7.5 | 15.617 | 3.876 | 0.856 | 23.301045 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.0802 | 1.16 | 1.80518 / 25.43 | element 1 |
| 2 | 30.2915 | 7.3 | 1.62012 / 49.66 | element 2 |
| 3 | -258.6038 | 0.17 | air |  |
| 4 | 30.2583 | 5.6 | 1.62374 / 47.1 | element 3 |
| 5 | 203.5944 | d5 | air |  |
| 6 | 27.3251 | 1.04 | 1.734 / 51.49 | element 4 |
| 7 | 11.8094 | 3.95 | air |  |
| 8 | -23.1741 | 1.04 | 1.6968 / 55.52 | element 5 |
| 9 | 15.5878 | 3.1 | 1.84666 / 23.88 | element 6 |
| 10 | 162.3555 | d10 | air |  |
| 11 | -16.3682 | 1 | 1.6968 / 55.52 | element 7 |
| 12 | -27.695 | d12 | air |  |
| 13 | 110.1269 | 2.6726 | 1.757 / 47.87 | element 8 |
| 14 | -43.5026 | 0.6433 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 20.5138 | 4.9219 | 1.6968 / 55.52 | element 9 |
| 17 | -106.5718 | 3.2576 | air |  |
| 18 | -23.2475 | 1.4025 | 1.84666 / 23.88 | element 10, asphere |
| 19 | 21.0405 | 6.0991 | air |  |
| 20 | 372.7992 | 3.9223 | 1.56873 / 63.16 | element 11 |
| 21 | -15.7166 | 0.1342 | air |  |
| 22 | 26.3505 | 3.9299 | 1.56873 / 63.16 | element 12 |
| 23 | -101.39 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | -1.9088E-05 | -5.1486E-08 | 3.3866E-10 | 5E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is told once for the whole invention: a field angle of 15 to 45 degrees at a zoom ratio
  of 3.
- The patent prints no focal length for position 2.
