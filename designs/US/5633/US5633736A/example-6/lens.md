# Scan lens for a laser printer on film, 27.17 mm

- lens: US5633736A/example-6
- source: US5633736A
- example: Example 6 (table 7), in text.md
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
- Entrance pupil diameter 9.57.
- Half field: 9.407 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.023 | 15 | 1.51509 | BK-7 |
| 2 | 135.811 | 8.256 | air |  |
| 3 | -1912.42 | 11.5 | 1.82939 | LASF-010 (Ohara) |
| 4 | -74.7421 | 0.15 | air |  |
| 5 | 216.85 | 12.518 | 1.82939 | LASF-010 (Ohara) |
| 6 | -122.465 | 0.2 | air |  |
| 7 | 53.0957 | 9.5 | 1.82939 | LASF-010 (Ohara) |
| 8 | 78.6332 | 0.15 | air |  |
| 9 | 34.4449 | 24.771 | 1.82939 | LASF-010 (Ohara) |
| 10 | 17.65 | 4.698 | air |  |
| 11 | 21.8514 | 8.3 | 1.82939 | LASF-010 (Ohara) |
| 12 | 58.2268 | 9.3475 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.17 | mm | 0.054 | printed | Table 7 notes (EF) |
| bf | distance from the last surface to the image |  | 9.3475 | mm | 0.02 | printed | Table 7 notes (BF) |
| image_height | height of the middle ray at 8.2306 degrees | stop 70 in front of surface 1 | 3.8703 | mm | 0.012 | printed | Table 7 (ACTUAL RAY HT.) |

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
- This table does not name the glasses. They are recognized by index and Abbe number: BK-7 and
  LASF-010, the names in the tables next to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
