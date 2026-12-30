# Zoom lens, 12 elements, 10.3 to 19.8 mm, f/3.5 to 4.6

- lens: US7075730B2/embodiment-2
- source: US7075730B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 19.8
- f_number: 3.5 to 4.6
- half_field_deg: 52.9 to 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 12 elements and 2 aspheric surfaces. The focal length is 10.3 to 19.8 mm
at f/3.5 to 4.6, with a half field of 52.9 to 34.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 10.3 | 3.5 | 52.9 | 22.07 | 1 | 11.08 | 36.529728 |
| 2 | 15.5 | not given | not given | 11.66 | 6.92 | 5.16 | 44.159531 |
| 3 | 19.8 | 4.6 | 34.5 | 6.92 | 10.47 | 1.61 | 51.775181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 855.604 | 2.2 | 1.6779 / 55.3 | element 1, asphere |
| 2 | 18.638 | 16.19 | air |  |
| 3 | -104.987 | 1.2 | 1.834807 / 42.7 | element 2 |
| 4 | 20.466 | 1.25 | air |  |
| 5 | 20.302 | 4.5 | 1.84666 / 23.9 | element 3 |
| 6 | 55.84 | d6 | air |  |
| 7 | 163.166 | 1.1 | 1.834 / 37.2 | element 4 |
| 8 | 12.506 | 4.59 | 1.536535 / 46.7 | element 5 |
| 9 | -114.891 | 0.09 | air |  |
| 10 | 23.328 | 2.8 | 1.576559 / 46.5 | element 6 |
| 11 | -37.016 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | -30.8 | 1.2 | 1.767079 / 50.2 | element 7 |
| 14 | 79.785 | 0.16 | air |  |
| 15 | 59.68 | 1 | 1.589407 / 39.7 | element 8 |
| 16 | 18.409 | 2.6 | 1.771912 / 29.2 | element 9 |
| 17 | 467.942 | d17 | air |  |
| 18 | 16.276 | 5.4 | 1.43875 / 95 | element 10 |
| 19 | -29.89 | 0.09 | air |  |
| 20 | -174.128 | 0.75 | 1.834 / 37.2 | element 11 |
| 21 | 14.196 | 5.7 | 1.48749 / 70.2 | element 12 |
| 22 | -28.27 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.21103E-05 | -4.0735E-08 | 6.98306E-11 | -6.88215E-14 | 3.05918E-17 |
| 22 | 0 | 5.68063E-05 | 2.92257E-07 | -1.66003E-10 | 2.90448E-11 | -7.13569E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 19.8 | mm | 0.0792 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 15.3129). The
  patent means something else, or the number was misread.
