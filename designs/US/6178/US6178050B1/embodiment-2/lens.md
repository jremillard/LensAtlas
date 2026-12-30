# Zoom lens, 11 elements, 46.011 to 77.2 mm, f/4 to 6.7

- lens: US6178050B1/embodiment-2
- source: US6178050B1
- example: Table 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 46.011 to 77.2
- f_number: 4 to 6.7
- half_field_deg: 36 to 24.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 11
elements and 3 aspheric surfaces. The focal length is 46.011 to 77.2 mm at f/4 to 6.7, with a half
field of 36 to 24.4 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 46.6 | infinity | 4 | 36 | 2.92 | 14.35 | 20.5 |
| 2 | 55 | infinity | 4.7 | 32.1 | 2.92 | 10.06 | 31.71 |
| 3 | 77.2 | infinity | 6.7 | 24.4 | 2.92 | 3.2 | 61.32 |
| 4 | 46.011 | 2359.4 | not given | not given | 2.5 | 14.78 | 20.5 |
| 5 | 54.177 | 2352.4 | not given | not given | 2.5 | 10.48 | 31.71 |
| 6 | 75.533 | 2329.6 | not given | not given | 2.49 | 3.63 | 61.32 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.971 | 2 | 1.6968 / 55.5 | element 1 |
| 2 | 19.002 | 5.83 | air |  |
| 3 | 320.023 | 2.6 | 1.48749 / 70.2 | element 2 |
| 4 | -252.47 | 0.66 | air |  |
| 5 | 50.527 | 3.2 | 1.6393 / 44.9 | element 3 |
| 6 | 99.516 | 5.47 | air |  |
| 7 | 19.328 | 3.2 | 1.70154 / 41.2 | element 4 |
| 8 | 24.845 | 5.84 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 27.902 | 3.68 | 1.51634 / 53.3 | element 5 |
| 11 | -31.156 | 1.4 | 1.80518 / 25.4 | element 6 |
| 12 | 401.538 | 1.86 | air | asphere |
| 13 | -372.362 | 1.2 | 1.74147 / 43.3 | element 7 |
| 14 | 40.527 | 3.03 | 1.744 / 44.8 | element 8 |
| 15 | -32.022 | d15 | air | asphere |
| 16 | -104.574 | 3.7 | 1.59551 / 39.2 | element 9, asphere |
| 17 | -24.131 | 0.66 | air |  |
| 18 | -41.296 | 1.6 | 1.788 / 47.4 | element 10 |
| 19 | -99.091 | 4.91 | air |  |
| 20 | -18.681 | 2 | 1.788 / 47.4 | element 11 |
| 21 | -93.353 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -3.337E-07 | -1.356E-08 | 1.375E-10 |
| 15 | 0 | 1.594E-05 | 6.002E-08 | -1.551E-10 |
| 16 | 0 | -1.341E-06 | 3.328E-09 | -1.816E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46.6 | mm | 0.186 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 20.5 | mm | 0.15 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 31.71 | mm | 0.15 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 77.2 | mm | 0.309 | printed | Table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 61.32 | mm | 0.15 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for an object at infinity, 4 to 6 for a near one: the patent says that object
  and film are 2.45 m apart. The object distances follow from that. The film stays in place.
- The patent does not number the diaphragm; here it is surface 9, so every later number is one
  higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
