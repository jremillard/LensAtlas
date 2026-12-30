# Scan lens for a laser printer on film, 27 mm

- lens: US5633736A/example-2
- source: US5633736A
- example: Example 2 (table 3), in text.md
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
- Entrance pupil diameter 9.14.
- Half field: 8.41 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.7505 | 10.231 | 1.51509 | BK-7 |
| 2 | 111.735 | 9.297 | air |  |
| 3 | -3043.89 | 8.2 | 1.79884 | SF-6 |
| 4 | -81.1064 | 0.15 | air |  |
| 5 | 242.253 | 9 | 1.79884 | SF-6 |
| 6 | -90.6475 | 0.2 | air |  |
| 7 | 51.9944 | 8.5 | 1.79884 | SF-6 |
| 8 | 92.1109 | 0.15 | air |  |
| 9 | 32.3631 | 24.858 | 1.79884 | SF-6 |
| 10 | 15.3355 | 6.543 | air |  |
| 11 | 17.5232 | 9 | 1.79884 | SF-6 |
| 12 | 40.7438 | 6.34 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27 | mm | 0.054 | printed | Table 3 notes (EF) |
| bf | distance from the last surface to the image |  | 6.34 | mm | 0.02 | printed | Table 3 notes (BF) |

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
- The image heights are not given in the form of the other tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
