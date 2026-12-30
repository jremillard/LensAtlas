# Wide-angle zoom lens for a reflex camera, 11 elements, 18.5 to 33.99 mm, f/4.2 to 5.8

- lens: US6853497B2/embodiment-1
- source: US6853497B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 33.99
- f_number: 4.2 to 5.8
- half_field_deg: 50.7 to 33.2
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens by Pentax for a single-lens reflex camera on 35 mm film. The negative front
group and the two groups behind it move. 11 elements, 2 aspheric surfaces.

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

| position | focal length | F-number | half field (deg) | d8 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 18.5 | 4.2 | 50.7 | 14.5 | 7.24 | 37 |
| 2 | 23.99 | 4.7 | 43.4 | 7.74 | 4.31 | 44.61 |
| 3 | 33.99 | 5.8 | 33.2 | 1.4 | 1.4 | 58.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.174 | 1.5 | 1.77250 / 49.6 | element 1 |
| 2 | 14.648 | 8.49 | air |  |
| 3 | 57.681 | 1.5 | 1.77250 / 49.6 | element 2 |
| 4 | 18.098 | 4.76 | air |  |
| 5 | 64.183 | 2.6 | 1.52538 / 56.3 | element 3, asphere |
| 6 | 27.812 | 1.9 | air | asphere |
| 7 | 83.922 | 3.63 | 1.80518 / 25.4 | element 4 |
| 8 | -87.099 | d8 | air |  |
| 9 | 24.334 | 4.33 | 1.53172 / 48.9 | element 5 |
| 10 | -18.211 | 1.6 | 1.83400 / 37.2 | element 6 |
| 11 | -131.698 | d11 | air |  |
| 12 | infinity | 1.7 | air | stop |
| 13 | 45.117 | 2.77 | 1.54814 / 45.8 | element 7 |
| 14 | -31.049 | 0.15 | air |  |
| 15 | 31.703 | 3.66 | 1.51742 / 52.4 | element 8 |
| 16 | -18.187 | 1.5 | 1.79952 / 42.2 | element 9 |
| 17 | 177.316 | 5.73 | air |  |
| 18 | 79.749 | 2 | 1.84666 / 23.8 | element 10 |
| 19 | 20.911 | 1.42 | air |  |
| 20 | -384.068 | 2.64 | 1.69680 / 55.5 | element 11 |
| 21 | -25.001 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | -2.2215E-06 | 1.4363E-07 | -7.2523E-10 |
| 6 | -1 | -4.8036E-05 | 4.3888E-08 | -9.1037E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 23.99 | mm | 0.096 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 33.99 | mm | 0.136 | printed | Table 1 in text.md |
| bf_1 | back focal distance | position 1 | 37 | mm | 0.111 | printed | Table 1 in text.md |
| bf_2 | back focal distance | position 2 | 44.61 | mm | 0.134 | printed | Table 1 in text.md |
| bf_3 | back focal distance | position 3 | 58.19 | mm | 0.175 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the conic constant of surfaces 5 and 6 as "-0.10000 x 10", which is -1: both are
  parabolas with extra terms.
- The aperture stop has no row in the printed table. The text puts it 1.70 mm in front of surface
  12. It is surface 12 here, so all later surfaces have one number more than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
