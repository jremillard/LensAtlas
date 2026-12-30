# Mapping lens, f = 300 inches, F/20, field 40 degrees

- lens: US4832472A/table-iv
- source: US4832472A
- example: Table IV, in text.md
- type: aerial and satellite camera
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 20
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
- Image: surface 20, sphere with the radius -10390.294637.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2111.545104 | 101.6 | 1.484939 | FK51 |
| 2 | 2687.88609 | 999.026298 | air |  |
| 3 | 994.611854 | 101.6 | 1.484939 | FK51 |
| 4 | 1527.390773 | 6.401486 | air |  |
| 5 | 1093.061263 | 46.565769 | 1.693272 | LAKN14 |
| 6 | 810.718241 | 867.176142 | air |  |
| 7 | -9096.771519 | 101.6 | 1.484939 | FK51 |
| 8 | -1756.390188 | 12.7 | 1.693272 | LAKN14 |
| 9 | -19368.841145 | 2.54 | air |  |
| 10 | infinity | 2.54 | air | aperture stop |
| 11 | -26452.060609 | 101.6 | 1.693272 | LAKN14 |
| 12 | -4086.954361 | 101.6 | 1.484939 | FK51 |
| 13 | -3415.286134 | 73.013976 | air |  |
| 14 | -3148.481917 | 47.120505 | 1.693272 | LAKN14 |
| 15 | -2762.00108 | 38.1 | air |  |
| 16 | -1180.646534 | 45.252716 | 1.484939 | FK51 |
| 17 | -1258.651001 | 190.046661 | air |  |
| 18 | -1278.744763 | 61.232085 | 1.484939 | FK51 |
| 19 | -1107.684373 | 6440.319352 | air |  |
| 20 | -10390.294637 |  |  | image |

Materials are the printed index at 0.65 µm, the middle of the range of 0.5 to 0.8 µm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7620 | mm | 30.5 | printed | text and claims: 300 inches |
| bf | distance from the last surface to the image |  | 6440.319352 | mm | 3 | printed | Table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 40 degrees; half of it is used here.
- Table II prints the index of each glass at five wavelengths, see text.md. It is for the first
  lens; the other two use the same glasses.
- The table was read by an AI from the text of the patent and traced before it was taken.
