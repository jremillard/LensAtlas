# Symmetrical wide angle copying lens, 6 elements, 210 mm, f/5.6

- lens: US4490019A/embodiment
- source: US4490019A
- example: Embodiment
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 210
- f_number: 5.6
- half_field_deg: 24
- magnification: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A wide angle copying lens for one to one, by Ricoh. Six thick meniscus lenses bend around the stop,
and the corners of the picture get the full aperture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 378.222 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.15 | 19 | 1.65844 / 50.9 | element 1 |
| 2 | 40.03 | 4.11 | air |  |
| 3 | 88.68 | 2.31 | 1.58921 / 41.1 | element 2 |
| 4 | 29.34 | 0.38 | air |  |
| 5 | 30.34 | 8.63 | 1.61117 / 55.9 | element 3 |
| 6 | 156.5 | 8.03 | air |  |
| 7 | infinity | 8.03 | air | stop |
| 8 | -156.5 | 8.63 | 1.61117 / 55.9 | element 4 |
| 9 | -30.34 | 0.38 | air |  |
| 10 | -29.34 | 2.31 | 1.58921 / 41.1 | element 5 |
| 11 | -88.68 | 4.11 | air |  |
| 12 | -40.03 | 19 | 1.65844 / 50.9 | element 6 |
| 13 | -46.15 | 378.2227 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 210 | mm | 0.84 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius R_12 is printed -40.3. It is read as -40.03, the mirror image of R_2 = 40.03: the patent
  says that the lens is perfectly symmetrical, and the first table gives 40.03 too.
- Object distance: calculated for the magnification of 1 : 1 that the patent names. It is not
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
