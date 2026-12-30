# Scan lens for a laser printer on film, 53.95 mm

- lens: US5633736A/example-10
- source: US5633736A
- example: Example 10 (table 11), in text.md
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
- Stop: 70 in front of surface 1.
- Entrance pupil diameter 9.56.
- Half field: 8.231 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.1825 | 4 | 1.51509 | BK-7 |
| 2 | 92.6682 | 5.005 | air |  |
| 3 | -128.298 | 9 | 1.79883 | SFL-6 |
| 4 | -50.1277 | 0.642 | air |  |
| 5 | 94.257 | 9 | 1.79883 | SFL-6 |
| 6 | -184.339 | 0.177 | air |  |
| 7 | 34.5115 | 18 | 1.83951 | SFL-57 |
| 8 | 24.4424 | 7.962 | air |  |
| 9 | 186.648 | 6.124 | 1.51509 | BK-7 |
| 10 | -60.0977 | 40.1107 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.95 | mm | 0.108 | printed | Table 11 notes (EF) |
| bf | distance from the last surface to the image |  | 40.1107 | mm | 0.02 | printed | Table 11 notes (BF) |
| image_height | height of the middle ray at 8.2306 degrees | stop 70 in front of surface 1 | 7.7633 | mm | 0.023 | printed | Table 11 (ACTUAL RAY HT.) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index at 587.6 nm with three decimals and the names of the glasses. The
  laser has 632.8 nm (printed as "632.8 um"), and only with the index at that color do the printed
  numbers come out, to a few parts in 100,000. The index here is calculated from the catalog index
  and Abbe number of the named glass.
- Two mirrors move the beam: a spinning hologram 70 in front of the lens for the lines and a tilting
  mirror 24 in front of it for the page. So the stop lies at different places in the two directions.
  Here it is the place of the hologram.
- The table was read by an AI from the text of the patent and traced before it was taken.
