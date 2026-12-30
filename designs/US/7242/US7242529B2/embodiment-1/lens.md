# Zoom lens, 11 elements, 6.49 to 18.5 mm

- lens: US7242529B2/embodiment-1
- source: US7242529B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 18.5
- f_number: not given
- half_field_deg: 30.9 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 11 elements and 5 aspheric surfaces. The focal length is 6.49 to 18.5 mm, with a half field of
30.9 to 10.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | not given | 30.9 | 0.5 | 10.95 | 6.08 | 3.41 | 0.610666 |
| 2 | 10.93 | not given | 18.3 | 5.5 | 5.96 | 4.02 | 5.47 | 0.569101 |
| 3 | 18.5 | not given | 10.9 | 9.75 | 1.7 | 1.96 | 7.53 | 0.579761 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.056 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 9.333 | 2.45 | air |  |
| 3 | infinity | 4.775 | 1.90366 / 31.3 |  |
| 4 | infinity | 4.775 | 1.90366 / 31.3 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 21.575 | 1.93 | 1.7725 / 49.6 | element 2 |
| 7 | -21.575 | d7 | air |  |
| 8 | -30.65 | 0.5 | 1.7725 / 49.6 | element 3 |
| 9 | 12.757 | 0.56 | air |  |
| 10 | -43.74 | 0.5 | 1.6968 / 55.5 | element 4 |
| 11 | 8.89 | 1.11 | 1.84666 / 23.8 | element 5 |
| 12 | 42.87 | d12 | air |  |
| 13 | infinity | 0.65 | air | stop |
| 14 | 9.33 | 1.6 | 1.58913 / 61.2 | element 6, asphere |
| 15 | 40.542 | d15 | air |  |
| 16 | 12.256 | 1.53 | 1.6968 / 55.5 | element 7 |
| 17 | -93.92 | 0.2 | air |  |
| 18 | 7.335 | 2.19 | 1.48749 / 70.2 | element 8 |
| 19 | -30.95 | 0.7 | 1.84666 / 23.8 | element 9 |
| 20 | 8.533 | 0.92 | air |  |
| 21 | 10.882 | 1.75 | 1.5247 / 56 | element 10, asphere |
| 22 | 10.128 | d22 | air | asphere |
| 23 | -11.511 | 3.35 | 1.5247 / 56 | element 11, asphere |
| 24 | -9.203 | 0.25 | air | asphere |
| 25 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.6 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | -0.71144 | -1.2613e-05 | 1.007e-07 | -1.3841e-08 |  |  |
| 21 | 0.010788 | -3.2958e-05 | 1.019e-05 | -2.2416e-06 | 1.1743e-07 |  |
| 22 | 0.64119 | 0.0012035 | -1.0692e-05 | 3.1632e-06 | -2.2666e-07 | 1.3318e-08 |
| 23 | 1.20237 | -0.0018873 | -5.1911e-05 | 5.541e-06 | -6.8991e-07 | 1.1048e-08 |
| 24 | 0.021971 | -0.0017664 | 4.0635e-05 | -1.1093e-06 | -6.986e-09 | -8.5621e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10.93 | mm | 0.0437 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 18.5 | mm | 0.074 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 6.43695), `f_2`
  (calculated 10.8175), `f_3` (calculated 18.3378). The patent means something else, or the number
  was misread.
- Table 1 prints the refractive indices with two decimals only (1.85, 1.90, 1.77, 1.70, 1.59, 1.49,
  1.52). They are entered here with the full values of the glasses that the Abbe numbers name and
  that the other tables of the patent use: 1.84666, 1.90366, 1.7725, 1.6968, 1.58913, 1.48749,
  1.5247 and 1.51633. With them the three printed focal lengths follow to 0.05 %, without them they
  are 0.9 % too short.
