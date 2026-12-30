# Magnifying endoscope objective, 13 elements, up to 2.92 times

- lens: US7511892B2/example-2
- source: US7511892B2
- example: Example 2, tables 4 and 5, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.27 to 1.195
- f_number: 5.98 to 7.55
- half_field_deg: 65.75
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Image-acquisition optical
system". It shows a normal wide-angle view, and by moving two or three groups it becomes a small
microscope that sees tissue in close contact at 2.92 times. It has 13 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.75 degrees at the weakest magnification.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d13 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1.27 | 5.98 | 15 | 0.23 | 0.05 | 3.35 |
| 2 | 1.458 | 7.49 | 1.33 | 0.23 | 0.92 | 2.49 |
| 3 | 1.195 | 7.55 | 0.02 | 3.19 | 0.22 | 0.22 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88814 / 40.78 | element 1 |
| 2 | 0.9665 | 0.568 | air |  |
| 3 | infinity | 0.48 | 1.51564 / 75.00 | filter plate |
| 4 | infinity | 0.214 | air |  |
| 5 | -5.91 | 0.808 | 1.48915 / 70.23 | element 2 |
| 6 | -1.307 | 0.02 | air |  |
| 7 | -1.6595 | 0.88 | 1.48915 / 70.23 | element 3 |
| 8 | -1.0864 | 0.269 | 1.85504 / 23.78 | element 4 |
| 9 | -1.5285 | 0.016 | air |  |
| 10 | 4.2597 | 0.645 | 1.48915 / 70.23 | element 5 |
| 11 | -1.428 | 0.2 | 2.01169 / 28.27 | element 6 |
| 12 | -2.1072 | 0.06 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -1.7184 | 0.16 | 1.60520 / 65.44 | element 7 |
| 15 | 2.1085 | 0.768 | 1.59667 / 35.31 | element 8 |
| 16 | -1.7891 | d16 | air |  |
| 17 | -10.6213 | 0.2 | 1.56606 / 60.67 | element 9 |
| 18 | 2.1389 | d18 | air |  |
| 19 | 3.6629 | 1.003 | 1.49846 / 81.54 | element 10 |
| 20 | -7.965 | 0.047 | air |  |
| 21 | 3.4408 | 0.507 | 1.48915 / 70.23 | element 11 |
| 22 | 7.1498 | 0.042 | air |  |
| 23 | 2.9775 | 1.209 | 1.48915 / 70.23 | element 12 |
| 24 | -7.0513 | 0.199 | air |  |
| 25 | -4.0321 | 0.327 | 1.93429 / 18.90 | element 13 |
| 26 | 5.1945 | 0.56 | air |  |
| 27 | infinity | 0.31 | 1.52498 / 59.89 | filter plate |
| 28 | infinity | 0.781 | air |  |
| 29 | infinity | 1.2 | 1.50801 / 60.00 | filter plate |
| 30 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.27 | mm | 0.00508 | printed | lens table of Example 2, tables 4 and 5 in text.md |
| f_2 | focal length | position 2 | 1.458 | mm | 0.00583 | printed | lens table of Example 2, tables 4 and 5 in text.md |
| f_3 | focal length | position 3 | 1.195 | mm | 0.00478 | printed | lens table of Example 2, tables 4 and 5 in text.md |
| m_1 | magnification | position 1 | -0.08 |  | 0.006 | printed | variable parameters of Example 2 in text.md |
| m_2 | magnification | position 2 | -0.7 |  | 0.0028 | printed | variable parameters of Example 2 in text.md |
| m_3 | magnification | position 3 | -2.92 |  | 0.0117 | printed | variable parameters of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space, from the cover glass to the image, has only its name in the table and no number.
  The printed magnifications and focus follow with 0 mm.
- The half field stands in table 1 of the patent, in the line ".epsilon.", a misprint for the
  .omega. of condition (5), and holds for position 1. A ray traced at this angle meets the image
  within 2 percent of the largest image height that follows from two other lines of that table.
- The table was read by an AI from the text of the patent and traced before it was taken.
