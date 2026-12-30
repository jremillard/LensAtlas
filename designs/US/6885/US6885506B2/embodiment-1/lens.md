# Wide-angle zoom lens for reflex cameras, 18.6-53.3 mm, f/3.4-5.8, embodiment 1

- lens: US6885506B2/embodiment-1
- source: US6885506B2
- example: Embodiment 1, table 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 18.6 to 53.35
- f_number: 3.4 to 5.8
- half_field_deg: 50.8 to 21.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 15 elements
and 4 aspheric surfaces. The focal length is 18.6 to 53.35 mm at f/3.4 to 5.8, with a half field of
50.8 to 21.9 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d12 | d17 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.4 | 50.8 | 31.58 | 16.25 | 1.66 | 15.4 | 36.99 |
| 2 | 24 | 3.7 | 42.6 | 19.45 | 12.52 | 3.99 | 13.07 | 43.61 |
| 3 | 35 | 4.5 | 31.7 | 8.61 | 6.26 | 8.26 | 8.81 | 55.72 |
| 4 | 53.35 | 5.8 | 21.9 | 1.4 | 3.1 | 14.76 | 2.3 | 74.22 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 282.135 | 1.6 | 1.713 / 53.9 | element 1 |
| 2 | 23.418 | 0.2 | 1.527 / 43.7 | element 2 |
| 3 | 17.581 | 8.94 | air | asphere |
| 4 | 102.77 | 1.6 | 1.6968 / 55.5 | element 3 |
| 5 | 29.83 | 0.1 | air |  |
| 6 | 20.83 | 2.2 | 1.52538 / 56.3 | element 4, asphere |
| 7 | 21.503 | 4.49 | air | asphere |
| 8 | 51.142 | 3.9 | 1.84666 / 23.8 | element 5 |
| 9 | 147.819 | d9 | air |  |
| 10 | 42.416 | 4.4 | 1.60342 / 38 | element 6 |
| 11 | -32.595 | 1.6 | 1.8061 / 40.9 | element 7 |
| 12 | -441.748 | d12 | air | stop |
| 13 | 78.284 | 2.98 | 1.51742 / 52.4 | element 8 |
| 14 | -48.704 | 0.1 | air |  |
| 15 | 30.798 | 4.46 | 1.51742 / 52.4 | element 9 |
| 16 | -37.106 | 1.3 | 1.84666 / 23.8 | element 10 |
| 17 | 174.35 | d17 | air |  |
| 18 | 909.325 | 3.04 | 1.69895 / 30.1 | element 11 |
| 19 | -39.452 | 1.3 | 1.79952 / 42.2 | element 12 |
| 20 | 57.044 | d20 | air |  |
| 21 | -3344.056 | 4.55 | 1.52538 / 56.3 | element 13, asphere |
| 22 | -21.541 | 0.1 | air |  |
| 23 | 790.017 | 2.01 | 1.55963 / 61.2 | element 14 |
| 24 | 886.113 | 1.98 | air |  |
| 25 | -41.556 | 1.5 | 1.84666 / 23.9 | element 15 |
| 26 | -72.183 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | -1.163E-07 | -1.8732E-08 | 3.0062E-11 |
| 6 | -1 | -2.8609E-06 | -2.6403E-08 | 7.1114E-11 |
| 7 | -1 | -9.5796E-06 | -2.1E-08 | 4.8454E-11 |
| 21 | -1 | -2.0968E-05 | -2.2282E-08 | 5.4838E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | Embodiment 1, table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 36.99 | mm | 0.3 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 1, table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.61 | mm | 0.3 | printed | Embodiment 1, table 1 in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | Embodiment 1, table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 55.72 | mm | 0.3 | printed | Embodiment 1, table 1 in text.md |
| f_4 | focal length | position 4 | 53.35 | mm | 0.213 | printed | Embodiment 1, table 1 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 74.22 | mm | 0.3 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 22 is printed as 21.541 and was read as -21.541: only then do all four focal
  lengths and back distances follow (to 0.03 %).
- The stop is 1.70 mm in front of surface 13 and moves with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
