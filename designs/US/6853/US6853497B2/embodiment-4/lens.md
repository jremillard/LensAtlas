# Wide-angle zoom lens for a reflex camera, 12 elements, 18.62 to 33.81 mm, f/4.1 to 5.8

- lens: US6853497B2/embodiment-4
- source: US6853497B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.62 to 33.81
- f_number: 4.1 to 5.8
- half_field_deg: 50.6 to 33.5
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
| 1 | 18.62 | 4.1 | 50.6 | 16.21 | 7.69 | 37 |
| 2 | 24.1 | 4.7 | 43.3 | 8.42 | 4.77 | 44.82 |
| 3 | 33.81 | 5.8 | 33.5 | 1.4 | 1.4 | 58.26 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.8 | 1.5 | 1.77250 / 49.6 | element 1 |
| 2 | 14.9 | 7.49 | air |  |
| 3 | 55.963 | 1.5 | 1.77250 / 49.6 | element 2 |
| 4 | 18.556 | 3.61 | air |  |
| 5 | 41.459 | 2.2 | 1.52538 / 56.3 | element 3, asphere |
| 6 | 27.768 | 3.22 | air | asphere |
| 7 | 92.741 | 3.31 | 1.80518 / 25.4 | element 4 |
| 8 | -92.741 | d8 | air |  |
| 9 | 25.758 | 3.8 | 1.53172 / 48.9 | element 5 |
| 10 | -25.758 | 1.6 | 1.83400 / 37.2 | element 6 |
| 11 | -379.03 | d11 | air |  |
| 12 | infinity | 1.7 | air | stop |
| 13 | 50.501 | 2.45 | 1.54814 / 45.8 | element 7 |
| 14 | -50.501 | 0.3 | air |  |
| 15 | 37.704 | 3.48 | 1.51742 / 52.4 | element 8 |
| 16 | -20.16 | 1.5 | 1.79952 / 42.2 | element 9 |
| 17 | -225 | 8.11 | air |  |
| 18 | 98.268 | 1.5 | 1.84666 / 23.8 | element 10 |
| 19 | 22.534 | 1.37 | air |  |
| 20 | 197.685 | 2.91 | 1.48749 / 70.2 | element 11 |
| 21 | -28.799 | 0.1 | air |  |
| 22 | -170.4 | 2.35 | 1.48749 / 70.2 | element 12 |
| 23 | -42.904 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 8.7937E-06 | 1.3764E-07 | -5.8615E-10 |
| 6 | -1 | -3.8471E-05 | 6.5361E-08 | -8.8873E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.62 | mm | 0.0745 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 24.1 | mm | 0.0964 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 33.81 | mm | 0.1352 | printed | Table 4 in text.md |
| bf_1 | back focal distance | position 1 | 37 | mm | 0.111 | printed | Table 4 in text.md |
| bf_2 | back focal distance | position 2 | 44.82 | mm | 0.134 | printed | Table 4 in text.md |
| bf_3 | back focal distance | position 3 | 58.26 | mm | 0.175 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant of surfaces 5 and 6 as "-0.10000 x 10", which is -1: both are
  parabolas with extra terms.
- The aperture stop has no row in the printed table. The text puts it 1.70 mm in front of surface
  12. It is surface 12 here, so all later surfaces have one number more than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
