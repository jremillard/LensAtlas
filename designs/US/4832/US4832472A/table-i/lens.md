# Mapping lens, f = 200 inches, F/20, field 60 degrees

- lens: US4832472A/table-i
- source: US4832472A
- example: Table I, in text.md
- type: aerial and satellite camera
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 20
- half_field_deg: 30.0
- wavelength_um: 0.65
- reading: AI

## Description

A very large lens for mapping the ground, by Lockheed. It has ten elements of two kinds of glass,
and its sharp image lies on a curved surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 0.65 µm.
- The patent gives lengths in inches. They were multiplied by 25.4 here.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image: surface 20, sphere with the radius -8587.42156.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1239.0739 | 101.6 | 1.484939 | FK51 |
| 2 | 1630.611547 | 68.453203 | air |  |
| 3 | 725.367993 | 197.591324 | 1.484939 | FK51 |
| 4 | 1056.26855 | 4.248937 | air |  |
| 5 | 761.841783 | 31.043855 | 1.693272 | LAKN14 |
| 6 | 534.971193 | 703.749901 | air |  |
| 7 | -4019.481115 | 30.324654 | 1.484939 | FK51 |
| 8 | -786.079352 | 8.466658 | 1.693272 | LAKN14 |
| 9 | -10634.348531 | 1.280058 | air |  |
| 10 | infinity | 1.713865 | air | aperture stop |
| 11 | -14135.280873 | 73.947655 | 1.693272 | LAKN14 |
| 12 | -1626.650315 | 78.357044 | 1.484939 | FK51 |
| 13 | -2142.885935 | 2.526411 | air |  |
| 14 | -2297.03564 | 31.413679 | 1.693272 | LAKN14 |
| 15 | -1821.210607 | 10.16 | air |  |
| 16 | -946.747687 | 30.168494 | 1.484939 | FK51 |
| 17 | -880.035324 | 144.528311 | air |  |
| 18 | -730.687921 | 40.821407 | 1.484939 | FK51 |
| 19 | -672.186413 | 4248.70372 | air |  |
| 20 | -8587.42156 |  |  | image |

Materials are the printed index at 0.65 µm, the middle of the range of 0.5 to 0.8 µm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5080 | mm | 20.3 | printed | text and claims: 200 inches |
| bf | distance from the last surface to the image |  | 4248.70372 | mm | 3 | printed | Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 60 degrees; half of it is used here.
- Table II prints the index of each glass at five wavelengths, see text.md. It is for the first
  lens; the other two use the same glasses.
- The table was read by an AI from the text of the patent and traced before it was taken.
