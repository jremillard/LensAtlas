# Zoom lens, 6 elements, 36.168 to 68.443 mm, f/3.8 to 7.2

- lens: US5479295A/embodiment-4
- source: US5479295A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.168 to 68.443
- f_number: 3.8 to 7.2
- half_field_deg: 30.3 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 6 elements and one
aspheric surface. The focal length is 36.168 to 68.443 mm at f/3.8 to 7.2, with a half field of 30.3
to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 36.1676 | 3.8 | 30.3 | 12.7994 | 8.837757 |
| 2 | 50.2332 | 5.3 | 23.1 | 7.0596 | 23.4619 |
| 3 | 68.4432 | 7.2 | 17.5 | 3.1328 | 42.50027 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.0064 | 2.01 | 1.72 / 50.2 | element 1 |
| 2 | 38.2403 | 1.26 | air |  |
| 3 | -18.0504 | 2.51 | 1.79668 / 45.4 | element 2 |
| 4 | 15.4694 | 5.02 | 1.5186 / 70 | element 3 |
| 5 | -18.4163 | 0.13 | air |  |
| 6 | 45.9519 | 2.39 | 1.58913 / 61.1 | element 4 |
| 7 | -22.3814 | 1.8 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -29.23758 | 3.14 | 1.73077 / 40.5 | element 5, asphere |
| 10 | -20.1298 | 4.4 | air |  |
| 11 | -11.0843 | 1.51 | 1.6968 / 55.6 | element 6 |
| 12 | -55.7871 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -3.675 | 1.764E-05 | 1.447E-07 | 1.736E-09 | -4.735E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1676 | mm | 0.145 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50.2332 | mm | 0.201 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 68.4432 | mm | 0.274 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.8125 | mm | 0.0353 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.3358 | mm | 0.0933 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.1383 | mm | 0.165 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 50.4793), `f_3`
  (calculated 68.9942), `bf_2` (calculated 23.4619), `bf_3` (calculated 42.5003). The patent prints
  spaces for this position that do not give them.
- Asphere: the patent does not say what its k means. As 1 + K it gives a spot in the tele position 3
  to 5 times smaller, so it is read that way.
