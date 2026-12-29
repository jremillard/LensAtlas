# Catadioptric microscope objective, 14 elements, 9.4112 mm

- lens: US6842298B1/table-3
- source: US6842298B1
- example: Table 3
- type: microscope objective
- elements: 14
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.4112
- numerical_aperture: 0.85
- wavelength_um: 0.157
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Broad
band DUV, VUV long-working distance catadioptric imaging system". It has 14 elements, mirrors and
lenses together. The light passes some lenses more than once, and every pass is a row of the table.
The focal length is 9.4112 mm (calculated, not printed).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis. After a mirror the light runs the
  other way, so thicknesses are negative until the next mirror. The material after a mirror is the
  one before it.
- Refractive index is at the wavelength 157 nm.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: 25 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.999.
- Field: image heights up to 0.132.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.695296 | 4 | 1.558611 | element 1, CaF2 |
| 2 | -37.093413 | 18.962478 | air |  |
| 3 | -8.620183 | 2 | 1.558611 | element 2, CaF2 |
| 4 | -10.369405 | 0.5 | air |  |
| 5 | 11.074443 | 2 | 1.558611 | element 3, CaF2 |
| 6 | 21.480782 | 3.99975 | air |  |
| 7 | 78.490827 | 5 | 1.558611 | element 4, CaF2 |
| 8 | 47.787034 | 13.247601 | air |  |
| 9 | 178.58276 | 5 | 1.558611 | element 5, CaF2 |
| 10 | 72.427167 | 71.003404 | air |  |
| 11 | -73.55544 | 5 | 1.558611 | element 6, CaF2 |
| 12 | -131.363604 | -5 | mirror | element 6, fused silica |
| 13 | -73.55544 | -71.003404 | air |  |
| 14 | 72.427167 | -5 | 1.558611 | element 5, CaF2 |
| 15 | 178.58276 | -13.247601 | air |  |
| 16 | 47.787034 | -5 | 1.558611 | element 4, CaF2 |
| 17 | 78.490827 | 5 | mirror | element 4, fused silica |
| 18 | 47.787034 | 13.247601 | air |  |
| 19 | 178.58276 | 5 | 1.558611 | element 5, CaF2 |
| 20 | 72.427167 | 71.003404 | air |  |
| 21 | -73.55544 | 5 | 1.558611 | element 6, CaF2 |
| 22 | -131.363604 | 4.999004 | air |  |
| 23 | -10.2578 | 5.565984 | 1.558611 | element 7, CaF2 |
| 24 | -10.504881 | 22.77639 | air |  |
| 25 | 13.922164 | 2.498855 | 1.558611 | element 8, CaF2 |
| 26 | 13.063636 | 14.648618 | air |  |
| 27 | 176.911005 | 4 | 1.558611 | element 9, CaF2 |
| 28 | -153.13093 | 6.591557 | air |  |
| 29 | 71.277073 | 4 | 1.558611 | element 10, CaF2 |
| 30 | 150.529695 | 58.60825 | air |  |
| 31 | 158.344855 | 7.324261 | 1.558611 | element 11, CaF2 |
| 32 | -105.293511 | 0.499719 | air |  |
| 33 | 54.468603 | 7.222634 | 1.558611 | element 12, CaF2 |
| 34 | 330.201607 | 0.5 | air |  |
| 35 | 26.746267 | 7.815818 | 1.558611 | element 13, CaF2 |
| 36 | 46.758643 | 0.5 | air |  |
| 37 | 13.839957 | 8.581743 | 1.558611 | element 14, CaF2 |
| 38 | 15.918572 | 13.159604 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 13.159604 | mm | 0.0526 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The first row of the patent's table, STO, is the stop. Surface 1 here is surface 2 there.
- The patent prints a field of 0.264 mm diameter for the numerical aperture of 0.85, and 0.58 mm for
  0.386.
