# Lens for a wide band infrared camera, 5 elements, 100 mm

- lens: US5940224A/table-3
- source: US5940224A
- example: Table 3, FIG. 3
- type: infrared objective
- elements: 6
- surfaces: sphere, conic
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 100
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
| 1 | 104.84783 | 28.3 | 2.25231 | zinc sulfide, asphere |
| 2 | 605.71641 | 5.507107 | air |  |
| 3 | 5790.06711 | 10 | 2.5142 | amorphous AMTIR-1 |
| 4 | 197.77724 | 7.099669 | air |  |
| 5 | 134.42742 | 10 | 1.675088 | sapphire |
| 6 | 97.19013 | 45.264695 | air |  |
| 7 | 81.69827 | 10 | 2.25231 | zinc sulfide, asphere |
| 8 | 112.88156 | 9.057795 | air |  |
| 9 | 99.68424 | 9 | 2.25231 | zinc sulfide |
| 10 | 334.80216 | 5.810309 | air |  |
| 11 | infinity | 3 | 2.25231 | spectral filter, zinc sulfide |
| 12 | infinity | 4 | air |  |
| 13 | infinity | 3 | 2.25231 | window of the cooled chamber, zinc sulfide |
| 14 | infinity | 3.9 | air |  |
| 15 | infinity | 19.1 | air | stop |

Materials are indexes at 4 µm. Table 2 of the patent, for 5, 4, 3, 2 and 1 µm: AMTIR-1 2.5108,
2.5142, 2.518, 2.5306, 2.605; sapphire 1.624479, 1.675088, 1.711967, 1.737655, 1.755693; zinc
sulfide 2.24661, 2.25231, 2.25772, 2.265047, 2.292647.

| surface | K |
|---|---|
| 1 | -0.126163 |
| 7 | -0.628128 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | 4 µm | 100 | mm | 0.4 | printed | table 3 |
| bf | distance from the last surface to the image | 4 µm | 19.1 | mm | 0.06 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the printed indexes the image lies 19.0 to 19.14 mm behind the stop from 2 to 5 µm (printed
  19.1), and the focal length is 99.8 to 100.0 mm.
- Surfaces 1 and 7 are aspheric with a conic constant only.
- The table was read by an AI from the text of the patent and traced before it was taken.
