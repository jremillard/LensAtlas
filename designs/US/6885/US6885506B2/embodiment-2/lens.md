# Wide-angle zoom lens for reflex cameras, 18.6-53.3 mm, f/3.3-5.8, embodiment 2

- lens: US6885506B2/embodiment-2
- source: US6885506B2
- example: Embodiment 2, table 2 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 18.6 to 53.34
- f_number: 3.3 to 5.8
- half_field_deg: 50.8 to 21.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 17 elements
and 3 aspheric surfaces. The focal length is 18.6 to 53.34 mm at f/3.3 to 5.8, with a half field of
50.8 to 21.7 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d14 | d19 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.3 | 50.8 | 15.54 | 26.18 | 2.39 | 15.4 | 40.06447 |
| 2 | 24 | 3.7 | 42.7 | 12.31 | 12.56 | 2.52 | 15.27 | 48.2521 |
| 3 | 35.04 | 4.4 | 31.5 | 6.86 | 4.39 | 7.5 | 10.28 | 60.15274 |
| 4 | 53.34 | 5.8 | 21.7 | 1.51 | 3.1 | 15.49 | 2.3 | 78.75684 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.276 | 1.6 | 1.804 / 46.6 | element 1 |
| 2 | 22.879 | 0.3 | 1.527 / 43.7 | element 2 |
| 3 | 18.377 | 5.75 | air | asphere |
| 4 | 42.505 | 1.6 | 1.7725 / 49.6 | element 3 |
| 5 | 22.746 | 0.86 | air |  |
| 6 | 20.801 | 2.5 | 1.52538 / 56.3 | element 4 |
| 7 | 24.676 | 8.35 | air | asphere |
| 8 | -71.771 | 1.5 | 1.6968 / 55.5 | element 5 |
| 9 | 71.771 | 0.16 | air |  |
| 10 | 46.627 | 4.1 | 1.84666 / 23.8 | element 6 |
| 11 | 761.058 | d11 | air |  |
| 12 | 69.053 | 5.04 | 1.59551 / 39.2 | element 7 |
| 13 | -23.456 | 1.6 | 1.834 / 37.2 | element 8 |
| 14 | -89.4 | d14 | air | stop |
| 15 | 49.46 | 4.14 | 1.51633 / 64.1 | element 9 |
| 16 | -36.708 | 0.2 | air |  |
| 17 | 43.573 | 5.11 | 1.51633 / 64.1 | element 10 |
| 18 | -25.073 | 1.3 | 1.85026 / 32.3 | element 11 |
| 19 | -1098.297 | d19 | air |  |
| 20 | -59.457 | 3.14 | 1.84666 / 23.8 | element 12 |
| 21 | -25.425 | 1.3 | 1.7859 / 44.2 | element 13 |
| 22 | 135.314 | d22 | air |  |
| 23 | -2678.694 | 0.3 | 1.527 / 43.7 | element 14, asphere |
| 24 | -113.799 | 5.42 | 1.55963 / 61.2 | element 15 |
| 25 | -23.286 | 0.1 | air |  |
| 26 | 99.154 | 6.53 | 1.51633 / 64.1 | element 16 |
| 27 | -28.885 | 1.03 | air |  |
| 28 | -43.52 | 1.5 | 1.85026 / 32.3 | element 17 |
| 29 | 62.884 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | 8.3218E-07 | 1.8285E-08 | -5.4982E-11 |
| 7 | -1 | 8.6049E-06 | -2.3086E-08 | 1.1096E-10 |
| 23 | -1 | -2.8311E-05 | -3.4547E-09 | -3.2575E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | Embodiment 2, table 2 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 2, table 2 in text.md |
| f_3 | focal length | position 3 | 35.04 | mm | 0.14 | printed | Embodiment 2, table 2 in text.md |
| f_4 | focal length | position 4 | 53.34 | mm | 0.213 | printed | Embodiment 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** the printed back distances (38.09, 46.29, 58.18 and 76.76 mm) are 2.0 mm
  shorter than those of a ray tracer at all four positions; the focal lengths fit to 0.05 %. So the
  back distances are not used here.
- The stop is 1.70 mm in front of surface 15 and moves with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
