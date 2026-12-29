# Catadioptric microscope objective, 16 elements, 9.3749 mm

- lens: US6842298B1/table-2
- source: US6842298B1
- example: Table 2
- type: microscope objective
- elements: 16
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.3749
- wavelength_um: 0.193304
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Broad
band DUV, VUV long-working distance catadioptric imaging system". It has 16 elements, mirrors and
lenses together. The light passes some lenses more than once, and every pass is a row of the table.
The focal length is 9.3749 mm (calculated, not printed).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis. After a mirror the light runs the
  other way, so thicknesses are negative until the next mirror. The material after a mirror is the
  one before it.
- Refractive index is at the wavelength 193.3 nm.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: 25 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 15.
- Field: not given.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.85042 | 3.5 | 1.560287 | element 1, fused silica |
| 2 | -24.379754 | 15.135303 | air |  |
| 3 | -12.478841 | 2 | 1.560287 | element 2, fused silica |
| 4 | -16.341363 | 0.5 | air |  |
| 5 | 20.417844 | 2 | 1.560287 | element 3, fused silica |
| 6 | -619.526297 | 11.13089 | air |  |
| 7 | 81.628617 | 5 | 1.560287 | element 4, fused silica |
| 8 | 46.38262 | 10.124973 | air |  |
| 9 | 135.620838 | 5 | 1.560287 | element 5, fused silica |
| 10 | 73.040816 | 73.826866 | air |  |
| 11 | -125.932264 | 5 | 1.560287 | element 6, fused silica |
| 12 | -164.108468 | -5 | mirror | element 6, fused silica |
| 13 | -125.932264 | -73.826866 | air |  |
| 14 | 73.040816 | -5 | 1.560287 | element 5, fused silica |
| 15 | 135.620838 | -10.124973 | air |  |
| 16 | 46.38262 | -5 | 1.560287 | element 4, fused silica |
| 17 | 81.628617 | 5 | mirror | element 4, fused silica |
| 18 | 46.38262 | 10.124973 | air |  |
| 19 | 135.620838 | 5 | 1.560287 | element 5, fused silica |
| 20 | 73.040816 | 73.826866 | air |  |
| 21 | -125.932264 | 5 | 1.560287 | element 6, fused silica |
| 22 | -164.108468 | 4.997981 | air |  |
| 23 | -7.217097 | 7.368018 | 1.560287 | element 7, fused silica |
| 24 | -8.200826 | 4.888611 | air |  |
| 25 | -5.753897 | 2.495664 | 1.560287 | element 8, fused silica |
| 26 | -7.26511 | 0.49962 | air |  |
| 27 | -116.880084 | 2 | 1.560287 | element 9, fused silica |
| 28 | -41.098609 | 0.537963 | air |  |
| 29 | 21.822865 | 9.566301 | 1.560287 | element 10, fused silica |
| 30 | 19.261704 | 59.973849 | air |  |
| 31 | 674.092453 | 4.5 | 1.560287 | element 11, fused silica |
| 32 | -107.489747 | 0.5 | air |  |
| 33 | 27.666171 | 2.998671 | 1.560287 | element 12, fused silica |
| 34 | 25.945185 | 6.495392 | air |  |
| 35 | 74.468846 | 5.52337 | 1.560287 | element 13, fused silica |
| 36 | -174.813731 | 0.5 | air |  |
| 37 | 39.024119 | 5.297476 | 1.560287 | element 14, fused silica |
| 38 | 119.056539 | 0.5 | air |  |
| 39 | 22.33152 | 5.527379 | 1.560287 | element 15, fused silica |
| 40 | 37.203165 | 0.5 | air |  |
| 41 | 12.178229 | 6.998013 | 1.560287 | element 16, fused silica |
| 42 | 20.810308 | 10.113383 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 10.113383 | mm | 0.0405 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The first row of the patent's table, STO, is the stop. Surface 1 here is surface 2 there.
- Aperture: the text prints a pupil with this diameter.
