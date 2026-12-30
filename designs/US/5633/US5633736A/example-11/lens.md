# Scan lens for a laser printer on film, 26.98 mm

- lens: US5633736A/example-11
- source: US5633736A
- example: Example 11 (table 12), in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.6328
- reading: AI

## Description

Focuses a red laser on microfilm while two mirrors sweep the beam in two directions. The entrance
pupils lie far in front of the lens, and the height on the film grows evenly with the angle. By
Eastman Kodak.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 632.8 nm (see the notes).

## System

- Object at infinity.
- Stop: 71 in front of surface 1.
- Entrance pupil diameter 9.14.
- Half field: 8.4079 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.4834 | 15.885 | 1.54526 | BALF-5 |
| 2 | 287.364 | 5.389 | air |  |
| 3 | infinity | 10.916 | 1.79884 | SF-6 |
| 4 | -56.0766 | 10.008 | air |  |
| 5 | -1464.21 | 9 | 1.79884 | SF-6 |
| 6 | -100.678 | 0.2 | air |  |
| 7 | 70.0432 | 8.947 | 1.79884 | SF-6 |
| 8 | 144.437 | 9.809 | air |  |
| 9 | 44.5149 | 46 | 1.79884 | SF-6 |
| 10 | 45.7245 | 6.248309 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.98 | mm | 0.054 | printed | Table 12 notes (EF) |
| image_height | height of the middle ray at 8.4079 degrees | stop 71 in front of surface 1 | 3.9324 | mm | 0.012 | printed | Table 12 (ACTUAL RAY HT.) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index at 587.6 nm with three decimals and the names of the glasses. The
  laser has 632.8 nm (printed as "632.8 um"), and only with the index at that color do the printed
  numbers come out, to a few parts in 100,000. The index here is calculated from the catalog index
  and Abbe number of the named glass.
- The stop is the place of the deflector.
- The table was read by an AI from the text of the patent and traced before it was taken.
