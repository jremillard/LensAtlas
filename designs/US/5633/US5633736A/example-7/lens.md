# Scan lens for a laser printer on film, 54.03 mm

- lens: US5633736A/example-7
- source: US5633736A
- example: Example 7 (table 8), in text.md
- type: laser scanning lens
- elements: 6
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
| 1 | -31.0214 | 4.183 | 1.51509 | BK-7 |
| 2 | -104.555 | 4.983 | air |  |
| 3 | -50.6343 | 8.949 | 1.79884 | SF-6 |
| 4 | -40.9417 | 0.15 | air |  |
| 5 | 534.535 | 7.25 | 1.79884 | SF-6 |
| 6 | -121.489 | 0.2 | air |  |
| 7 | 99.5818 | 7.25 | 1.79884 | SF-6 |
| 8 | 267.602 | 0.177 | air |  |
| 9 | 40.0994 | 21.1 | 1.79884 | SF-6 |
| 10 | 26.8715 | 14.055 | air |  |
| 11 | 59.0334 | 11.526 | 1.79884 | SF-6 |
| 12 | 151.299 | 24.581 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.03 | mm | 0.108 | printed | Table 8 notes (EF) |
| bf | distance from the last surface to the image |  | 24.581 | mm | 0.02 | printed | Table 8 notes (BF) |
| image_height | height of the middle ray at 8.2306 degrees | stop 70 in front of surface 1 | 7.7573 | mm | 0.023 | printed | Table 8 (ACTUAL RAY HT.) |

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
- This table does not name the glasses. They are recognized by index and Abbe number: BK-7 and SF-6,
  the names in the tables next to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
