# Zoom projection television lens with gap for a mirror, 38.8 to 43.2 mm F/4.5

- lens: US5442484A/embodiment-25
- source: US5442484A
- example: Embodiment 25, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 38.8 to 43.2
- f_number: 4.5
- half_field_deg: 44.9
- magnification: -0.06536
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for a rear projection television with liquid crystal panels, by Mitsubishi Electric. There is
a long gap between the front group and the rest, so that a mirror fits inside the lens and folds the
light path: the set becomes thin. The lens looks at the panel straight on (telecentric), through a
glass block that stands for the prisms that join red, green and blue. This one is a zoom.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d6 | d8 | d16 | d18 | magnification |
|---|---|---|---|---|---|---|
| 1 | 510.2204 | 103 | 4 | 18.26 | 16.45781 | -0.06536 |
| 2 | 511.1791 | 87 | 20 | 22.01 | 16.45256 | -0.07246 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 223.60991 | 18 | 1.69680/55.5 |  |
| 2 | 815.85357 | 0.2 | air |  |
| 3 | 218.87795 | 5 | 1.61293/37.0 |  |
| 4 | 60.82318 | 21.82 | air |  |
| 5 | 427.20443 | 4 | 1.63854/55.4 |  |
| 6 | 78.31506 | d6 | air |  |
| 7 | 1842.49361 | 14 | 1.80518/25.5 |  |
| 8 | -120.09981 | d8 | air |  |
| 9 | infinity | 62.6 | air | stop |
| 10 | -74.15737 | 3 | 1.80518/25.5 |  |
| 11 | 112.57176 | 26 | 1.71300/53.9 |  |
| 12 | -63.64452 | 0.2 | air |  |
| 13 | 173.92879 | 23 | 1.67790/55.5 |  |
| 14 | -137.9121 | 0.2 | air |  |
| 15 | -519.52669 | 3 | 1.49154/57.8 | asphere |
| 16 | -1100.36498 | d16 | air | asphere |
| 17 | infinity | 71 | 1.51680/64.2 |  |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 90.479412 | -9.43206E-09 | 2.89802E-11 | 5.47844E-15 | 5.66579E-18 |
| 16 | -2000 | 2.4638E-07 | 3.80317E-11 | 2.06938E-14 | 3.67889E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | magnification | position 1 | -0.06536 |  | 0.001 | printed | table |
| magnification_2 | magnification | position 2 | -0.07246 |  | 0.001 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal lengths printed: 38.8 and 43.2; the patent also prints a middle position (41.0) without its
  magnification: d6 95.0, d8 12.0, d16 20.00.
- Embodiment 15 is this lens at the middle position, so it is not listed.
- The object is the screen. Its distance is calculated from the printed magnifications 15.3 and
  13.8, and so is the distance to the panel.
- The table was read by an AI from the text of the patent and traced before it was taken.
