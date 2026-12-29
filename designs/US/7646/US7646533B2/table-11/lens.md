# Catadioptric microscope objective, 12 elements, 5.0577 mm, NA 0.97

- lens: US7646533B2/table-11
- source: US7646533B2
- example: Table 11
- type: microscope objective
- elements: 12
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0577
- numerical_aperture: 0.97
- wavelength_um: 0.266
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Small
ultra-high NA catadioptric objective". It has 12 elements, mirrors and lenses together. The light
passes some lenses more than once, and every pass is a row of the table. The focal length is 5.0577
mm (calculated, not printed), the numerical aperture on the side of the specimen 0.97.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis. After a mirror the light runs the
  other way, so thicknesses are negative until the next mirror. The material after a mirror is the
  one before it.
- Refractive index is at the wavelength 266 nm.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: 0.448 behind surface 10, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.812.
- Field: image heights up to 0.5.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.479 | 1.563 | 1.499683 | element 1, fused silica |
| 2 | 9.002 | 2.5 | air |  |
| 3 | 36.861 | 2.5 | 1.499683 | element 2, fused silica |
| 4 | -75.288 | 0.125 | air |  |
| 5 | 25.832 | 2.813 | 1.499683 | element 3, fused silica |
| 6 | 1469.98 | 0.125 | air |  |
| 7 | 7.763 | 1.874 | 1.499683 | element 4, fused silica |
| 8 | 6.48 | 5.516 | air |  |
| 9 | -10.611 | 2.801 | 1.499683 | element 5, fused silica |
| 10 | -9.389 | 0.865 | air |  |
| 11 | 139.617 | 9.574 | 1.499683 | element 6, fused silica |
| 12 | -17.917 | 0.625 | air |  |
| 13 | -22.937 | 2.5 | 1.499683 | element 7, fused silica |
| 14 | -13.655 | 0.125 | air |  |
| 15 | -26.113 | 2.5 | 1.499683 | element 8, fused silica |
| 16 | -13.608 | 0.125 | air |  |
| 17 | 9.138 | 3.125 | 1.499683 | element 9, fused silica |
| 18 | -173.251 | 2.499 | air |  |
| 19 | infinity | 11.598 | air |  |
| 20 | -166.466 | 2.813 | 1.499683 | element 10, fused silica |
| 21 | -172.097 | 1.316 | air |  |
| 22 | 112.593 | 4.359 | 1.499683 | element 11, fused silica |
| 23 | infinity | -4.359 | mirror | element 11, fused silica |
| 24 | 112.593 | -1.316 | air |  |
| 25 | -172.097 | -2.813 | 1.499683 | element 10, fused silica |
| 26 | -166.466 | -11.598 | air |  |
| 27 | 23.807 | 11.598 | mirror | element 12 |
| 28 | -166.466 | 2.813 | 1.499683 | element 10, fused silica |
| 29 | -172.097 | 1.316 | air |  |
| 30 | 112.593 | 4.359 | 1.499683 | element 11, fused silica |
| 31 | infinity | 0.375 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.375 | mm | 0.00253 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The patent gives a field of about 1.0 mm diameter on the specimen.
- The row STO of the patent's table is the stop. It divides the space between two lenses, which is
  one number here.
