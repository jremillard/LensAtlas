# Catadioptric microscope objective, 12 elements, 7.9999 mm, NA 0.97

- lens: US7646533B2/table-12
- source: US7646533B2
- example: Table 12
- type: microscope objective
- elements: 12
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.9999
- numerical_aperture: 0.97
- wavelength_um: 0.266
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Small
ultra-high NA catadioptric objective". It has 12 elements, mirrors and lenses together. The light
passes some lenses more than once, and every pass is a row of the table. The focal length is 7.9999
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
- Stop: 3.863 behind surface 12, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.52.
- Field: image heights up to 0.5.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.881 | 3 | 1.499683 | element 1, fused silica |
| 2 | -222.514 | 0.25 | air |  |
| 3 | 35.188 | 1.5 | 1.499683 | element 2, fused silica |
| 4 | 13.819 | 3 | air |  |
| 5 | 38.675 | 3 | 1.499683 | element 3, fused silica |
| 6 | 514.805 | 4.321 | air |  |
| 7 | 20.381 | 3 | 1.499683 | element 4, fused silica |
| 8 | 46.874 | 0.25 | air |  |
| 9 | 9.745 | 2.5 | 1.499683 | element 5, fused silica |
| 10 | 7.867 | 6.168 | air |  |
| 11 | 8.053 | 2.5 | 1.499683 | element 6, fused silica |
| 12 | 7.732 | 5.143 | air |  |
| 13 | -578.786 | 3 | 1.499683 | element 7, fused silica |
| 14 | -14.4 | 0.25 | air |  |
| 15 | 51.78 | 11.257 | 1.499683 | element 8, fused silica |
| 16 | -14.562 | 0.25 | air |  |
| 17 | 10.115 | 2 | 1.499683 | element 9, fused silica |
| 18 | -26.769 | 3 | air |  |
| 19 | infinity | 8.25 | air |  |
| 20 | -123.061 | 2.5 | 1.499683 | element 10, fused silica |
| 21 | -137.847 | 1.065 | air |  |
| 22 | 71.249 | 3.447 | 1.499683 | element 11, fused silica |
| 23 | infinity | -3.447 | mirror | element 11, fused silica |
| 24 | 71.249 | -1.065 | air |  |
| 25 | -137.847 | -2.5 | 1.499683 | element 10, fused silica |
| 26 | -123.061 | -8.25 | air |  |
| 27 | 18.535 | 8.25 | mirror | element 12 |
| 28 | -123.061 | 2.5 | 1.499683 | element 10, fused silica |
| 29 | -137.847 | 1.065 | air |  |
| 30 | 71.249 | 3.447 | 1.499683 | element 11, fused silica |
| 31 | infinity | 0.35 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.35 | mm | 0.0051 | printed | printed distance to the specimen |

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
