# Catadioptric microscope objective, 11 elements, 3.5828 mm, NA 0.97

- lens: US7646533B2/table-5
- source: US7646533B2
- example: Table 5
- type: microscope objective
- elements: 11
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5828
- numerical_aperture: 0.97
- wavelength_um: 0.266
- reading: AI

## Description

A catadioptric microscope objective by KLA-Tencor Technologies Corporation from the patent "Small
ultra-high NA catadioptric objective". It has 11 elements, mirrors and lenses together. The light
passes some lenses more than once, and every pass is a row of the table. The focal length is 3.5828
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
- Stop: 30.490 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 6.9506.
- Field: image heights up to 0.2.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.552 | 3.5 | 1.499683 | element 1, patent surface 29, fused silica |
| 2 | -18.789 | 57.934 | air | patent surface 28 |
| 3 | 65.271 | 4 | 1.499683 | element 2, patent surface 27, fused silica |
| 4 | -16.919 | 10.02 | air | patent surface 26 |
| 5 | 15.6 | 3.2 | 1.499683 | element 3, patent surface 25, fused silica |
| 6 | 5.663 | 2 | air | patent surface 24 |
| 7 | 18.878 | 4 | 1.499683 | element 4, patent surface 23, fused silica |
| 8 | -47.873 | 16.949 | air | patent surface 22 |
| 9 | 43.167 | 5 | 1.499683 | element 5, patent surface 21, fused silica |
| 10 | -7.278 | 1.555 | air | patent surface 20 |
| 11 | 7.208 | 11.03 | 1.499683 | element 6, patent surface 19, fused silica |
| 12 | -7.494 | 1.144 | air | patent surface 18 |
| 13 | infinity | 11 | air | patent surface 17 |
| 14 | -45.955 | 9.963 | 1.499683 | element 7, patent surface 16, fused silica |
| 15 | -40.125 | 9.573 | air | patent surface 15 |
| 16 | -150.981 | -9.573 | mirror | element 9, patent surface 14 |
| 17 | -40.125 | -9.963 | 1.499683 | element 7, patent surface 13, fused silica |
| 18 | -45.955 | -11 | air | patent surface 12 |
| 19 | 47.474 | 11 | mirror | element 10, patent surface 11 |
| 20 | -45.955 | 9.963 | 1.499683 | element 7, patent surface 10, fused silica |
| 21 | -40.125 | 9.573 | air | patent surface 9 |
| 22 | infinity | 3.735 | air | patent surface 8 |
| 23 | infinity | 16.129 | air | patent surface 7 |
| 24 | -267.813 | 3.968 | 1.499683 | element 8, patent surface 6, fused silica |
| 25 | -687.224 | -3.968 | mirror | element 8, patent surface 5, fused silica |
| 26 | -267.813 | -16.129 | air | patent surface 4 |
| 27 | 24.383 | 16.129 | mirror | element 11, patent surface 3 |
| 28 | -267.813 | 3.968 | 1.499683 | element 8, patent surface 2, fused silica |
| 29 | -687.224 | 0.3 | air | patent surface 1, to the specimen |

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
- The patent gives a field of about 0.4 mm diameter on the specimen.
- The table ends with a plane 30.490 from the last lens. That it is the pupil 506, where the text
  puts the stop, is a reading.
