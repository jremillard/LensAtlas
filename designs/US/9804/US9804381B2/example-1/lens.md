# Oblique-viewing endoscope objective, 4 elements, 0.6187 mm, f/6.375

- lens: US9804381B2/example-1
- source: US9804381B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.6187
- f_number: 6.375
- half_field_deg: 50
- wavelength_um: 0.5461
- reading: AI

## Description

An oblique-viewing endoscope objective by Olympus from the patent "Endoscope objective optical
system". It has 4 elements with spherical surfaces only. The focal length is 0.6187 mm at f/6.375,
with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of 4.3605 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2907 | 1.88815 / 40.76 |  |
| 2 | 0.6463 | 0.3101 | air |  |
| 3 | infinity | 2.2674 | 1.88815 / 40.76 | plane plate |
| 4 | infinity | 0.1453 | air |  |
| 5 | infinity | 0.126 | air | stop |
| 6 | 1.9264 | 0.5136 | 1.81078 / 40.92 |  |
| 7 | -1.9264 | 0.1744 | air |  |
| 8 | 2.2926 | 0.6395 | 1.51977 / 52.43 |  |
| 9 | -0.814 | 0.2907 | 1.93429 / 18.90 |  |
| 10 | -3.7607 | 0.2326 | air |  |
| 11 | infinity | 0.3876 | 1.523 / 65.13 | plane plate |
| 12 | infinity | 0.3886 | air |  |
| 13 | infinity | 0.3198 | 1.51825 / 64.14 | plane plate |
| 14 | infinity | 0.0097 | 1.515 / 64.00 | plane plate |
| 15 | infinity | 0.3876 | 1.507 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.6187 | mm | 0.00247 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The thick block behind the first lens is a prism that turns the direction of view. Its light path
  is drawn straight, as in the table.
- The patent says "nd" in the head of the tables; its text says that these are indices for the e
  line.
- The patent prints an image height of 0.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
