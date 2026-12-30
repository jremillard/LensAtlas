# Wide-angle zoom lens for a reflex camera, 12 elements, 18.62 to 33.89 mm, f/4.1 to 5.8

- lens: US6853497B2/embodiment-5
- source: US6853497B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.62 to 33.89
- f_number: 4.1 to 5.8
- half_field_deg: 50.6 to 33.4
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Pentax for a single-lens reflex camera on 35 mm film. The negative front
group and the two groups behind it move. 12 elements, 2 aspheric surfaces.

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

| position | focal length | F-number | half field (deg) | d8 | d11 | d23 |
|---|---|---|---|---|---|---|
| 1 | 18.62 | 4.1 | 50.6 | 15.02 | 8.47 | 37.02 |
| 2 | 24.04 | 4.7 | 43.4 | 7.91 | 5.13 | 44.93 |
| 3 | 33.89 | 5.8 | 33.4 | 1.4 | 1.4 | 58.82 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.623 | 1.5 | 1.77250 / 49.6 | element 1 |
| 2 | 14.9 | 7.75 | air |  |
| 3 | 66.393 | 1.5 | 1.77250 / 49.6 | element 2 |
| 4 | 18.346 | 3.58 | air |  |
| 5 | 40.464 | 2.2 | 1.52538 / 56.3 | element 3, asphere |
| 6 | 26.924 | 2.36 | air | asphere |
| 7 | 88.278 | 3.33 | 1.80518 / 25.4 | element 4 |
| 8 | -88.278 | d8 | air |  |
| 9 | 24.75 | 3.81 | 1.53172 / 48.9 | element 5 |
| 10 | -24.75 | 1.6 | 1.83400 / 37.2 | element 6 |
| 11 | -328.301 | d11 | air |  |
| 12 | infinity | 1.7 | air | stop |
| 13 | 45.385 | 2.51 | 1.54814 / 45.8 | element 7 |
| 14 | -45.385 | 0.3 | air |  |
| 15 | 38.025 | 3.46 | 1.51742 / 52.4 | element 8 |
| 16 | -19.31 | 1.5 | 1.79952 / 42.2 | element 9 |
| 17 | -2345.73 | 8.25 | air |  |
| 18 | 134.792 | 1.5 | 1.84666 / 23.8 | element 10 |
| 19 | 24.33 | 1.4 | air |  |
| 20 | 325.5 | 2.98 | 1.51633 / 64.1 | element 11 |
| 21 | -27.773 | 0.1 | air |  |
| 22 | -814.439 | 2.44 | 1.51742 / 52.4 | element 12 |
| 23 | -50.165 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 1.1264E-05 | 1.3342E-07 | -7.5733E-10 |
| 6 | -1 | -3.799E-05 | 4.9293E-08 | -9.7407E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.62 | mm | 0.0745 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 24.04 | mm | 0.0962 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 33.89 | mm | 0.1356 | printed | Table 5 in text.md |
| bf_1 | back focal distance | position 1 | 37.02 | mm | 0.111 | printed | Table 5 in text.md |
| bf_2 | back focal distance | position 2 | 44.93 | mm | 0.135 | printed | Table 5 in text.md |
| bf_3 | back focal distance | position 3 | 58.82 | mm | 0.176 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant of surfaces 5 and 6 as "-0.10000 x 10", which is -1: both are
  parabolas with extra terms.
- The aperture stop has no row in the printed table. The text puts it 1.70 mm in front of surface
  12. It is surface 12 here, so all later surfaces have one number more than in the patent.
- The heading above this table says "fourth embodiment" once. It is the fifth.
- The table was read by an AI from the text of the patent and traced before it was taken.
