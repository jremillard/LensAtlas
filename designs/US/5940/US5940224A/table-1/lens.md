# Lens for a wide band infrared camera, 5 elements, 45 mm

- lens: US5940224A/table-1
- source: US5940224A
- example: Table 1, FIG. 1
- type: infrared objective
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 45
- wavelength_um: 4
- reading: AI

## Description

A lens for a heat camera that works from 1 to 5 micrometers, by Nikon. Zinc sulfide, a chalcogenide
glass and sapphire together correct the color over this very wide band. The stop is the cold shield
inside the cooled detector, so no heat from the housing reaches the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 4 µm, from table 2.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.13469 | 10.361491 | 2.25231 | zinc sulfide |
| 2 | 428.74807 | 8.75363 | air |  |
| 3 | -74.84234 | 7 | 2.5142 | amorphous AMTIR-1 |
| 4 | 1119.61689 | 9.722352 | air |  |
| 5 | -55.63345 | 7 | 1.675088 | sapphire |
| 6 | -80.09188 | 1.862852 | air |  |
| 7 | -156.21943 | 10.699702 | 2.25231 | zinc sulfide |
| 8 | -61.1013 | 1.277404 | air | asphere |
| 9 | 54.69909 | 8.092913 | 2.25231 | zinc sulfide |
| 10 | 164.07333 | 6.697354 | air |  |
| 11 | infinity | 3 | 2.25231 | spectral filter, zinc sulfide |
| 12 | infinity | 4 | air |  |
| 13 | infinity | 3 | 2.25231 | window of the cooled chamber, zinc sulfide |
| 14 | infinity | 3.9 | air |  |
| 15 | infinity | 19.1 | air | stop |

Materials are indexes at 4 µm. Table 2 of the patent, for 5, 4, 3, 2 and 1 µm: AMTIR-1 2.5108,
2.5142, 2.518, 2.5306, 2.605; sapphire 1.624479, 1.675088, 1.711967, 1.737655, 1.755693; zinc
sulfide 2.24661, 2.25231, 2.25772, 2.265047, 2.292647.

| surface | K | A6 |
|---|---|---|
| 8 | -0.540489 | -9.00348E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 4 µm | 45 | mm | 0.4 | printed | table 1 |
| bf | distance from the last surface to the image | 4 µm | 19.1 | mm | 0.06 | printed | table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the printed indexes the image lies 19.0 to 19.14 mm behind the stop from 2 to 5 µm (printed
  19.1), and the focal length is 45.1 to 45.4 mm.
- The aspheric terms A and B of the table are the powers 4 and 6.
- The table was read by an AI from the text of the patent and traced before it was taken.
