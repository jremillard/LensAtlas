# Zoom lens for the illumination of a wafer stepper, 3x, 190 to 570 mm, 248 nm

- lens: US6563567B1/table-3
- source: US6563567B1
- example: Table 3, in text.md
- type: lithography, lenses
- elements: 7
- surfaces: sphere
- materials: fused silica, one index
- configurations: 4
- object: infinity
- wavelength_um: 0.24838
- reading: AI

## Description

A zoom lens for the light source of a wafer stepper, by Nikon. A diffractive plate at the diaphragm
spreads the laser beam into a ring or into several spots. The zoom lens makes that ring larger or
smaller in its image plane, where a fly-eye lens stands. Four groups of lenses with the powers
positive, negative, positive and negative are moved. All lenses are of quartz glass, and the light
leaves almost parallel to the axis at every position.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, as printed.

## System

- Object at infinity.
- Stop: surface 1, diameter 60.
- Entrance pupil diameter 60.
- Half field: 5.1 degrees.
- Image plane at the printed distance, the last thickness.

| position | focal length | d1 | d3 | d5 | d13 |
|---|---|---|---|---|---|
| 1 | 190 | 77.96687 | 15 | 40 | 142.49166 |
| 2 | 285 | 24.25432 | 105.08205 | 42.40557 | 103.70659 |
| 3 | 380 | 10 | 145.98277 | 51.65276 | 67.81301 |
| 4 | 570 | 10 | 172.83221 | 81.87262 | 10.74371 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | aperture diaphragm |
| 2 | 171.43815 | 18 | 1.50839 |  |
| 3 | -1132.08474 | d3 | air |  |
| 4 | 171.92962 | 10 | 1.50839 |  |
| 5 | 64.53113 | d5 | air |  |
| 6 | -60.25508 | 13 | 1.50839 |  |
| 7 | 723.78037 | 8.551388 | air |  |
| 8 | -675.45783 | 30 | 1.50839 |  |
| 9 | -110 | 1 | air |  |
| 10 | 1541.19265 | 40 | 1.50839 |  |
| 11 | -130 | 1 | air |  |
| 12 | 288.43523 | 30 | 1.50839 |  |
| 13 | -274.48506 | d13 | air |  |
| 14 | -1242.27153 | 13 | 1.50839 |  |
| 15 | 173.46912 | 60 | air |  |

The number in the material column is the index at 248 nm. It is that of fused silica.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 190 | mm | 0.38 | printed | general data |
| f_2 | focal length | position 2 | 285 | mm | 0.57 | printed | general data |
| f_3 | focal length | position 3 | 380 | mm | 0.76 | printed | general data |
| f_4 | focal length | position 4 | 570 | mm | 1.14 | printed | general data |

## Printed but not compared

- Image heights and angles of the chief ray at the image plane for 2.5, 3.6 and 5.1 degrees (Table
  4).

## Notes

- The lens works as a condenser for laser light, so sharpness on the axis was not a goal.
- The focal length and the printed length of 500 mm from the diaphragm to the image plane follow
  from the table at all four positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
