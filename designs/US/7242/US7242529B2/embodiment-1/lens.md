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
has 11 elements and 5 aspheric surfaces. The focal length is 6.49 to 18.5 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | not given | 30.9 | 0.5 | 10.95 | 6.08 | 3.41 | 0.518612 |
| 2 | 10.93 | not given | 18.3 | 5.5 | 5.96 | 4.02 | 5.47 | 0.482254 |
| 3 | 18.5 | not given | 10.9 | 9.75 | 1.7 | 1.96 | 7.53 | 0.574948 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.056 | 0.6 | 1.85 / 23.8 | element 1 |
| 2 | 9.333 | 2.45 | air |  |
| 3 | infinity | 4.775 | 1.9 / 31.3 |  |
| 4 | infinity | 4.775 | 1.9 / 31.3 |  |
| 5 | infinity | 0.2 | air |  |
| 6 | 21.575 | 1.93 | 1.77 / 49.6 | element 2 |
| 7 | -21.575 | d7 | air |  |
| 8 | -30.65 | 0.5 | 1.77 / 49.6 | element 3 |
| 9 | 12.757 | 0.56 | air |  |
| 10 | -43.74 | 0.5 | 1.7 / 55.5 | element 4 |
| 11 | 8.89 | 1.11 | 1.85 / 23.8 | element 5 |
| 12 | 42.87 | d12 | air |  |
| 13 | infinity | 0.65 | air | stop |
| 14 | 9.33 | 1.6 | 1.59 / 61.2 | element 6, asphere |
| 15 | 40.542 | d15 | air |  |
| 16 | 12.256 | 1.53 | 1.7 / 55.5 | element 7 |
| 17 | -93.92 | 0.2 | air |  |
| 18 | 7.335 | 2.19 | 1.49 / 70.2 | element 8 |
| 19 | -30.95 | 0.7 | 1.85 / 23.8 | element 9 |
| 20 | 8.533 | 0.92 | air |  |
| 21 | 10.882 | 1.75 | 1.52 / 56 | element 10, asphere |
| 22 | 10.128 | d22 | air | asphere |
| 23 | -11.511 | 3.35 | 1.52 / 56 | element 11, asphere |
| 24 | -9.203 | 0.25 | air | asphere |
| 25 | infinity | 1.48 | 1.52 / 64.1 |  |
| 26 | infinity | 0.6 | air |  |
| 27 | infinity | 0.5 | 1.52 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | -0.71144 | -1.2613E-05 | 1.007E-07 | -1.3841E-08 | 0 | 0 |
| 21 | 0.010788 | -3.2958E-05 | 1.019E-05 | -2.2416E-06 | 1.1743E-07 | 0 |
| 22 | 0.64119 | 1.2035E-03 | -1.0692E-05 | 3.1632E-06 | -2.2666E-07 | 1.3318E-08 |
| 23 | 1.20237 | -1.8873E-03 | -5.1911E-05 | 5.541E-06 | -6.8991E-07 | 1.1048E-08 |
| 24 | 0.021971 | -1.7664E-03 | 4.0635E-05 | -1.1093E-06 | -6.986E-09 | -8.5621E-10 |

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
