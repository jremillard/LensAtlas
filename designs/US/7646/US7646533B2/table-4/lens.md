# Catadioptric microscope objective, 9 elements, 4.6536 mm, NA 0.97

- lens: US7646533B2/table-4
- source: US7646533B2
- example: Table 4
- type: microscope objective
- elements: 9
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6536
- numerical_aperture: 0.97
- wavelength_um: 0.266
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Small
ultra-high NA catadioptric objective". It has 9 elements, mirrors and lenses together. The light
passes some lenses more than once, and every pass is a row of the table. The focal length is 4.6536
mm (calculated, not printed), the numerical aperture on the side of the specimen 0.97.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis. After a mirror the light runs the
  other way, so thicknesses are negative until the next mirror. The material after a mirror is the
  one before it.
- Refractive index is at the wavelength 266 nm.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent's order, counted
  from 1.

## System

- Object at infinity.
- Stop: 5.623 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 9.0281.
- Field: image heights up to 0.4.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -246.131 | 3.5 | 1.499683 | element 1, patent surface 24, fused silica |
| 2 | -7.989 | 0.1 | air | patent surface 23 |
| 3 | 27.207 | 2 | 1.499683 | element 2, patent surface 22, fused silica |
| 4 | -30.185 | 2.38 | air | patent surface 21 |
| 5 | -8.354 | 5.185 | 1.499683 | element 3, patent surface 20, fused silica |
| 6 | -9.929 | 10.991 | air | patent surface 19 |
| 7 | -40.672 | 25 | 1.499683 | element 4, patent surface 18, fused silica |
| 8 | -34.03 | 7.923 | air | patent surface 17 |
| 9 | -1215.7 | -7.923 | mirror | element 7, patent surface 16 |
| 10 | -34.03 | -25 | 1.499683 | element 4, patent surface 15, fused silica |
| 11 | -40.672 | -10.991 | air | patent surface 14 |
| 12 | 44.837 | 10.991 | mirror | element 8, patent surface 13 |
| 13 | -40.672 | 25 | 1.499683 | element 4, patent surface 12, fused silica |
| 14 | -34.03 | 7.923 | air | patent surface 11 |
| 15 | infinity | 0.8 | air | patent surface 10 |
| 16 | 8.049 | 2 | 1.499683 | element 5, patent surface 9, fused silica |
| 17 | -11.644 | 1.2 | air | patent surface 8 |
| 18 | infinity | 14.717 | air | patent surface 7 |
| 19 | -818.577 | 3.658 | 1.499683 | element 6, patent surface 6, fused silica |
| 20 | -698.747 | -3.658 | mirror | element 6, patent surface 5, fused silica |
| 21 | -818.577 | -14.717 | air | patent surface 4 |
| 22 | 23.366 | 14.717 | mirror | element 9, patent surface 3 |
| 23 | -818.577 | 3.658 | 1.499683 | element 6, patent surface 2, fused silica |
| 24 | -698.747 | 0.3 | air | patent surface 1, to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.02 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table starts at the specimen, 0.3 mm from the first surface. The light goes the other way
  here, from infinity to the specimen.
- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The patent gives a field of about 0.8 mm diameter on the specimen.
- The last row STO of the patent's table is the stop.
