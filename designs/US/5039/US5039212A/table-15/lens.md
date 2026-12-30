# Zoom copying lens, 6 single lenses, 200 mm at 1 : 1, f/7

- lens: US5039212A/table-15
- source: US5039212A
- example: Embodiment 8, tables 15 and 16
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 194 to 200
- f_number: 7.0
- magnification: -1.414 to -0.707
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a copying machine, by Ricoh. Six single lenses stand like mirror images on both
sides of the stop. They move apart a little to change between enlarging to 1.41 times, 1 : 1 and
reducing to 0.71 times, while original and copy stay in place.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d2 | d4 | d6 | d7 | d9 | d11 | bf |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 297.635 | 194 | 6.8 | 17.6 | 3.456 | 17.193 | 2.506 | 2.506 | 17.193 | 3.456 | 434.7217 |
| 2 | 369.215 | 200 | 7 | 20.4 | 2.468 | 16.724 | 0.922 | 0.922 | 16.724 | 2.468 | 369.2141 |
| 3 | 434.804 | 194 | 6.8 | 17.6 | 3.456 | 17.193 | 2.506 | 2.506 | 17.193 | 3.456 | 297.5939 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.617 | 3 | 1.56732 / 42.84 | element 1 |
| 2 | -470.846 | d2 | air |  |
| 3 | 193.193 | 9.219 | 1.72000 / 50.34 | element 2 |
| 4 | -79.702 | d4 | air |  |
| 5 | -51.095 | 7.198 | 1.76182 / 26.55 | element 3 |
| 6 | -68.187 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 68.187 | 7.198 | 1.76182 / 26.55 | element 4 |
| 9 | 51.095 | d9 | air |  |
| 10 | 79.702 | 9.219 | 1.72000 / 50.34 | element 5 |
| 11 | -193.193 | d11 | air |  |
| 12 | 470.846 | 3 | 1.56732 / 42.84 | element 6 |
| 13 | 63.617 | bf | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 194 | mm | 0.776 | printed | table 16 |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | table 16 |
| f_3 | focal length | position 3 | 194 | mm | 0.776 | printed | table 16 |
| magnification_1 | magnification | position 1 | -1.414 |  | 0.005656 | printed | table 16 |
| magnification_2 | magnification | position 2 | -1 |  | 0.004 | printed | table 16 |
| magnification_3 | magnification | position 3 | -0.707 |  | 0.002828 | printed | table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of lenses 1 and 6 is printed 1.56339 in every table and is taken as 1.56732 here, the
  glass LF6, which has the printed Abbe number of 42.84. It is proven: with 1.56732 the focal length
  of lens 1 is -80.000 (printed -80.001, for table 1) and the focal lengths of all the tables come
  out within 0.1 %; with 1.56339 they are 2 to 3 % too short.
- Object distance and image distance are not printed. They are calculated for the printed
  magnifications. The distance from original to copy then stays the same at all three
  magnifications, 817.5 to 817.5 mm.
- F-number and field: the F-number is for an object far away; the field is the half angle of view on
  the side of the original.
- The radii r2 and r12 are printed 470.846 and -470.846. Their signs are changed here: with the
  printed ones the focal length would be about eight times too long, with the changed ones it is
  right within 0.03 % at all three magnifications.
- The table was read by an AI from the text of the patent and traced before it was taken.
