# Catadioptric microscope objective, 15 elements, 10.71 mm

- lens: US6801358B2/table-4
- source: US6801358B2
- example: Table 4
- type: microscope objective
- elements: 15
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.71
- numerical_aperture: 0.7
- wavelength_um: 0.157
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Corporation from the patent "Broad band deep
ultraviolet/vacuum ultraviolet catadioptric imaging system". It has 15 elements, mirrors and lenses
together. The light passes some lenses more than once, and every pass is a row of the table. The
focal length is 10.71 mm (calculated, not printed).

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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.994.
- Field: image heights up to 0.75.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -228.09 | 4 | 1.558611 | element 1, CaF2 |
| 2 | -26.271 | 34.743 | air |  |
| 3 | 27.34 | 2.5 | 1.558611 | element 2, CaF2 |
| 4 | 78.838 | 10 | air |  |
| 5 | infinity | 0 | mirror | element 14 |
| 6 | infinity | -75.368 | air |  |
| 7 | 332.074 | -6 | 1.558611 | element 3, CaF2 |
| 8 | 75.615 | -84.484 | air |  |
| 9 | 53.058 | -7 | 1.558611 | element 4, CaF2 |
| 10 | 129.105 | -12 | air |  |
| 11 | 40.981 | -7 | 1.558611 | element 5, CaF2 |
| 12 | 128.091 | -7.48 | air |  |
| 13 | 69.614 | 7.48 | mirror | element 15 |
| 14 | 128.091 | 7 | 1.558611 | element 5, CaF2 |
| 15 | 40.981 | 12 | air |  |
| 16 | 129.105 | 7 | 1.558611 | element 4, CaF2 |
| 17 | 53.058 | 84.484 | air |  |
| 18 | 75.615 | 6 | 1.558611 | element 3, CaF2 |
| 19 | 332.074 | 75.368 | air |  |
| 20 | infinity | 39.173 | air |  |
| 21 | 24.018 | 15 | 1.558611 | element 6, CaF2 |
| 22 | 26.501 | 24.354 | air |  |
| 23 | -15.238 | 13.419 | 1.558611 | element 7, CaF2 |
| 24 | -26.901 | 1 | air |  |
| 25 | 355.973 | 7 | 1.558611 | element 8, CaF2 |
| 26 | -56.508 | 110.232 | air |  |
| 27 | 58.858 | 10 | 1.558611 | element 9, CaF2 |
| 28 | 1338.307 | 6.0469 | air |  |
| 29 | -54.89 | 10 | 1.558611 | element 10, CaF2 |
| 30 | -72.556 | 26.319 | air |  |
| 31 | -308.917 | 6.5 | 1.558611 | element 11, CaF2 |
| 32 | -95.467 | 1 | air |  |
| 33 | 34.0794 | 8 | 1.558611 | element 12, CaF2 |
| 34 | 110.3 | 1 | air |  |
| 35 | 16.407 | 9.697 | 1.558611 | element 13, CaF2 |
| 36 | 29.683 | 11.927 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 11.927 | mm | 0.0477 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the materials and prints no index at this wavelength. The indices follow from the
  usual dispersion formulas of fused silica and calcium fluoride.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- The first row of the patent's table, STO, is the stop. Surface 1 here is surface 2 there.
- The patent calls this design similar to its 0.7 NA design of FIG. 7. It prints no numerical
  aperture for this one.
- The patent says that the object extends from 0.25 mm to 0.75 mm off the axis.
