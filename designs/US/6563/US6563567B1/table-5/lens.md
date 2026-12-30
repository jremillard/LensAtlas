# Zoom lens for the illumination of a wafer stepper, 3x, 200 to 600 mm, 248 nm

- lens: US6563567B1/table-5
- source: US6563567B1
- example: Table 5, in text.md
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
negative, positive, negative and positive are moved. All lenses are of quartz glass, and the light
leaves almost parallel to the axis at every position.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248 nm, as printed.

## System

- Object at infinity.
- Stop: surface 1, diameter 60.
- Entrance pupil diameter 60.
- Half field: 4.8 degrees.
- Image plane at the printed distance, the last thickness.

| position | focal length | d1 | d3 | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 200 | 29.834241 | 176.157154 | 60.419144 | 9.456398 |
| 2 | 300 | 8.531256 | 121.422675 | 30.985358 | 114.927649 |
| 3 | 400 | 15.409789 | 70.99441 | 60.209359 | 129.25338 |
| 4 | 600 | 8.531256 | 10 | 162.07317 | 95.26251 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | aperture diaphragm |
| 2 | -185.0645 | 13 | 1.50839 |  |
| 3 | 3586.41632 | d3 | air |  |
| 4 | 384.28464 | 27.438625 | 1.50839 |  |
| 5 | -271.20132 | 1 | air |  |
| 6 | 97.04956 | 39.694311 | 1.50839 |  |
| 7 | -2482.11415 | 1 | air |  |
| 8 | 93.60504 | 21.938153 | 1.50839 |  |
| 9 | 144.9271 | 17.078265 | air |  |
| 10 | -219.42806 | 8 | 1.50839 |  |
| 11 | 52.67801 | d11 | air |  |
| 12 | -100.31175 | 13 | 1.50839 |  |
| 13 | -199.93788 | d13 | air |  |
| 14 | 713.30899 | 21.983709 | 1.50839 |  |
| 15 | -168.61553 | 60 | air |  |

The number in the material column is the index at 248 nm. It is that of fused silica.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 200 | mm | 0.4 | printed | general data |
| f_2 | focal length | position 2 | 300 | mm | 0.6 | printed | general data |
| f_3 | focal length | position 3 | 400 | mm | 0.8 | printed | general data |
| f_4 | focal length | position 4 | 600 | mm | 1.2 | printed | general data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the thickness of surface 6 is printed as 39.594311. With 39.694311 the image stays at
  the same place at all four positions, the focal lengths are 200.0, 300.0, 400.0 and 600.0 as
  printed, and the whole length is 500 mm as in the first example.
- The lens works as a condenser for laser light, so sharpness on the axis was not a goal.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
