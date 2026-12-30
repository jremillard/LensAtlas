# Mapping lens, f = 200 inches, F/15, field 40 degrees

- lens: US4832472A/table-iii
- source: US4832472A
- example: Table III, in text.md
- type: aerial and satellite camera
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 15
- half_field_deg: 20.0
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
- Half field: 20.0 degrees.
- Image: surface 20, sphere with the radius -6875.520056.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1396.696343 | 67.419652 | 1.484939 | FK51 |
| 2 | 1794.309924 | 666.373547 | air |  |
| 3 | 668.601304 | 67.733342 | 1.484939 | FK51 |
| 4 | 1013.976788 | 4.248937 | air |  |
| 5 | 729.221325 | 31.043855 | 1.693272 | LAKN14 |
| 6 | 541.423022 | 578.117437 | air |  |
| 7 | -7966.506292 | 68.199813 | 1.484939 | FK51 |
| 8 | -1073.304127 | 8.466658 | 1.693272 | LAKN14 |
| 9 | -13787.251623 | 1.71323 | air |  |
| 10 | infinity | 1.713865 | air | aperture stop |
| 11 | -11032.246008 | 66.625699 | 1.693272 | LAKN14 |
| 12 | -2054.102978 | 67.45163 | 1.484939 | FK51 |
| 13 | -2250.97025 | 48.690225 | air |  |
| 14 | -2108.047905 | 31.413679 | 1.693272 | LAKN14 |
| 15 | -1872.182844 | 25.4 | air |  |
| 16 | -908.679107 | 30.168494 | 1.484939 | FK51 |
| 17 | -972.293661 | 126.697765 | air |  |
| 18 | -842.972025 | 40.821407 | 1.484939 | FK51 |
| 19 | -728.225518 | 4290.733862 | air |  |
| 20 | -6875.520056 |  |  | image |

Materials are the printed index at 0.65 µm, the middle of the range of 0.5 to 0.8 µm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5080 | mm | 20.3 | printed | text and claims: 200 inches |
| bf | distance from the last surface to the image |  | 4290.733862 | mm | 3 | printed | Table III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 40 degrees; half of it is used here.
- Table II prints the index of each glass at five wavelengths, see text.md. It is for the first
  lens; the other two use the same glasses.
- The table was read by an AI from the text of the patent and traced before it was taken.
