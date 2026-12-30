# Scan lens for a laser printer on film, 54.02 mm

- lens: US5633736A/example-8
- source: US5633736A
- example: Example 8 (table 9), in text.md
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
| 1 | -31.1064 | 4.194 | 1.51509 | BK-7 |
| 2 | -103.666 | 4.986 | air |  |
| 3 | -52.9247 | 8.95 | 1.82939 | LASF-010 (Ohara) |
| 4 | -41.5045 | 0.15 | air |  |
| 5 | 380.484 | 7.25 | 1.82939 | LASF-010 (Ohara) |
| 6 | -146.103 | 0.2 | air |  |
| 7 | 104.234 | 7.25 | 1.82939 | LASF-010 (Ohara) |
| 8 | 244.357 | 0.177 | air |  |
| 9 | 40.38 | 21.1 | 1.82939 | LASF-010 (Ohara) |
| 10 | 27.1084 | 14.055 | air |  |
| 11 | 61.3343 | 11.53 | 1.82939 | LASF-010 (Ohara) |
| 12 | 174.548 | 24.562 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.02 | mm | 0.108 | printed | Table 9 notes (EF) |
| bf | distance from the last surface to the image |  | 24.562 | mm | 0.02 | printed | Table 9 notes (BF) |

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
