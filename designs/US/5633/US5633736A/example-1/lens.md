# Scan lens for a laser printer on film, 26.92 mm

- lens: US5633736A/example-1
- source: US5633736A
- example: Example 1 (table 2), in text.md
- type: laser scanning lens
- elements: 9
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
- Stop: 65.89 in front of surface 1.
- Entrance pupil diameter 9.56.
- Half field: 9.407 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51509 | BK-7 |
| 2 | infinity | 7.229 | air |  |
| 3 | -24.5755 | 2.81 | 1.49949 | K-10 |
| 4 | 1212.26 | 6.334 | 1.83951 | SFL-57 |
| 5 | 372.272 | 7.222 | air |  |
| 6 | -205.807 | 13.5 | 1.83951 | SFL-57 |
| 7 | -54.4437 | 1 | air |  |
| 8 | 255.486 | 14.321 | 1.83951 | SFL-57 |
| 9 | -96.7395 | 1 | air |  |
| 10 | 55.2834 | 13.792 | 1.83951 | SFL-57 |
| 11 | 86.0143 | 1 | air |  |
| 12 | 34.7582 | 9.74 | 1.83951 | SFL-57 |
| 13 | 50.4295 | 3 | air |  |
| 14 | 50.7879 | 15 | 1.83951 | SFL-57 |
| 15 | 15.043 | 5.757 | air |  |
| 16 | 17.8527 | 3.768 | 1.83951 | SFL-57 |
| 17 | 76.2142 | 4.0461 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.92 | mm | 0.054 | printed | Table 1 (EF) |
| bf | distance from the last surface to the image |  | 4.0461 | mm | 0.02 | printed | Table 1 (BF) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index at 587.6 nm with three decimals and the names of the glasses. The
  laser has 632.8 nm (printed as "632.8 um"), and only with the index at that color do the printed
  numbers come out, to a few parts in 100,000. The index here is calculated from the catalog index
  and Abbe number of the named glass.
- Two mirrors move the beam: a spinning hologram 65.89 in front of the lens for the lines and a
  tilting mirror 26.1 in front of it for the page. So the stop lies at different places in the two
  directions. Here it is the place of the hologram.
- The first element is a flat filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
