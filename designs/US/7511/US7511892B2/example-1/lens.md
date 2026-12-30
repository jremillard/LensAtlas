# Magnifying endoscope objective, 12 elements, up to 3 times

- lens: US7511892B2/example-1
- source: US7511892B2
- example: Example 1, tables 2 and 3, in text.md
- type: endoscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.281 to 1.162
- f_number: 5.4 to 7.65
- half_field_deg: 65.32
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Image-acquisition optical
system". It shows a normal wide-angle view, and by moving two or three groups it becomes a small
microscope that sees tissue in close contact at 3 times. It has 12 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.32 degrees at the weakest magnification.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d13 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1.281 | 5.4 | 15.55 | 0.07 | 0.02 | 3.58 |
| 2 | 1.576 | 7.61 | 1.5 | 0.07 | 2.1 | 1.51 |
| 3 | 1.162 | 7.65 | 0.02 | 3.18 | 0.3 | 0.22 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.28 | 1.88814 / 40.78 | element 1 |
| 2 | 0.8023 | 0.568 | air |  |
| 3 | infinity | 0.482 | 1.51564 / 75.00 | filter plate |
| 4 | infinity | 0.097 | air |  |
| 5 | -4.8631 | 0.713 | 1.48915 / 70.23 | element 2 |
| 6 | -1.1167 | 0.02 | air |  |
| 7 | -1.4293 | 0.88 | 1.48915 / 70.23 | element 3 |
| 8 | -1.1493 | 0.269 | 1.85504 / 23.78 | element 4 |
| 9 | -1.6087 | 0.016 | air |  |
| 10 | 4.1584 | 0.805 | 1.48915 / 70.23 | element 5 |
| 11 | -1.2835 | 0.2 | 2.01169 / 28.27 | element 6 |
| 12 | -1.8713 | 0.16 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -4.2096 | 0.16 | 1.60520 / 65.44 | element 7 |
| 15 | 1.3676 | 0.73 | 1.59667 / 35.31 | element 8 |
| 16 | -8.0776 | d16 | air |  |
| 17 | 48.2526 | 0.2 | 1.56606 / 60.67 | element 9 |
| 18 | 2.7107 | d18 | air |  |
| 19 | 4.6936 | 0.997 | 1.49846 / 81.54 | element 10 |
| 20 | -5.7816 | 0.04 | air |  |
| 21 | 2.6061 | 1.658 | 1.48915 / 70.23 | element 11 |
| 22 | -6.0493 | 0.22 | air |  |
| 23 | -4.2191 | 0.327 | 1.93429 / 18.90 | element 12 |
| 24 | 7.3794 | 1.06 | air |  |
| 25 | infinity | 0.6 | 1.51825 / 64.14 | filter plate |
| 26 | infinity | 0.231 | air |  |
| 27 | infinity | 0.8 | 1.50801 / 60.00 | filter plate |
| 28 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.281 | mm | 0.00512 | printed | lens table of Example 1, tables 2 and 3 in text.md |
| f_2 | focal length | position 2 | 1.576 | mm | 0.0063 | printed | lens table of Example 1, tables 2 and 3 in text.md |
| f_3 | focal length | position 3 | 1.162 | mm | 0.00465 | printed | lens table of Example 1, tables 2 and 3 in text.md |
| m_1 | magnification | position 1 | -0.08 |  | 0.006 | printed | variable parameters of Example 1 in text.md |
| m_2 | magnification | position 2 | -0.77 |  | 0.00308 | printed | variable parameters of Example 1 in text.md |
| m_3 | magnification | position 3 | -3 |  | 0.012 | printed | variable parameters of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space, from the cover glass to the image, has only its name in the table and no number.
  The printed magnifications and focus follow with 0 mm.
- The half field stands in table 1 of the patent, in the line ".epsilon.", a misprint for the
  .omega. of condition (5), and holds for position 1. A ray traced at this angle meets the image
  within 2 percent of the largest image height that follows from two other lines of that table.
- The table was read by an AI from the text of the patent and traced before it was taken.
