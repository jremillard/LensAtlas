# Scan lens for a laser printer on film, 53.59 mm

- lens: US5633736A/example-3
- source: US5633736A
- example: Example 3 (table 4), in text.md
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
- Entrance pupil diameter 9.14.
- Half field: 8.4169 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.922 | 9.282 | 1.51509 | BK-7 |
| 2 | 124.409 | 5.13 | air |  |
| 3 | infinity | 10.025 | 1.77867 | SF-56 |
| 4 | -61.8929 | 0.256 | air |  |
| 5 | 86.1752 | 10.969 | 1.77867 | SF-56 |
| 6 | -164.43 | 0.16 | air |  |
| 7 | 47.4251 | 24.959 | 1.77867 | SF-56 |
| 8 | 26.1336 | 7.188 | air |  |
| 9 | 50.1784 | 6.125 | 1.51509 | BK-7 |
| 10 | infinity | 33.52 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 53.59 | mm | 0.107 | printed | Table 4 notes (EF) |
| bf | distance from the last surface to the image |  | 33.52 | mm | 0.02 | printed | Table 4 notes (BF) |
| image_height | height of the middle ray at 8.4169 degrees | stop 70 in front of surface 1 | 7.8754 | mm | 0.024 | printed | Table 4 (ACTUAL RAY HT.) |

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
