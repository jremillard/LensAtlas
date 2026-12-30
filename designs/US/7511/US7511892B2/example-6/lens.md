# Magnifying endoscope objective, 9 elements, up to 2.32 times

- lens: US7511892B2/example-6
- source: US7511892B2
- example: Example 6, tables 14 and 15, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.847 to 1.82
- f_number: 6.95 to 8.46
- half_field_deg: 65.52
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Image-acquisition optical
system". It shows a normal wide-angle view, and by moving two or three groups it becomes a small
microscope that sees tissue in close contact at 2.32 times. It has 9 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.52 degrees at the weakest magnification.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d9 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 1.847 | 6.95 | 20 | 0.5 | 3.602 | 0.1 |
| 2 | 2.03 | 7.52 | 2 | 1.091 | 2.384 | 0.727 |
| 3 | 1.82 | 8.46 | 0.25 | 3.044 | 0.184 | 0.998 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.88814 / 40.78 | element 1 |
| 2 | 1.1268 | 0.73 | air |  |
| 3 | infinity | 0.62 | 1.51564 / 75.00 | filter plate |
| 4 | infinity | 1.379 | air |  |
| 5 | 7.6809 | 0.991 | 1.48915 / 70.23 | element 2 |
| 6 | -2.165 | 0.02 | air |  |
| 7 | 6.4186 | 0.834 | 1.64254 / 60.08 | element 3 |
| 8 | -1.8148 | 0.2 | 2.01169 / 28.27 | element 4 |
| 9 | -4.2665 | d9 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | -24.8289 | 0.2 | 1.60520 / 65.44 | element 5 |
| 12 | 1.3187 | 0.237 | 1.69417 / 31.07 | element 6 |
| 13 | 2.3305 | d13 | air |  |
| 14 | 13.1694 | 0.996 | 1.48915 / 70.23 | element 7 |
| 15 | -3.5702 | d15 | air |  |
| 16 | 3.4634 | 1.058 | 1.49846 / 81.54 | element 8 |
| 17 | -20.8439 | 0.42 | 1.93429 / 18.90 | element 9 |
| 18 | 7.6387 | 2.22 | air |  |
| 19 | infinity | 0.4 | 1.52498 / 59.89 | filter plate |
| 20 | infinity | 1 | air |  |
| 21 | infinity | 0.6 | 1.50801 / 60.00 | filter plate |
| 22 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.847 | mm | 0.00739 | printed | lens table of Example 6, tables 14 and 15 in text.md |
| f_2 | focal length | position 2 | 2.03 | mm | 0.00812 | printed | lens table of Example 6, tables 14 and 15 in text.md |
| f_3 | focal length | position 3 | 1.82 | mm | 0.00728 | printed | lens table of Example 6, tables 14 and 15 in text.md |
| m_1 | magnification | position 1 | -0.09 |  | 0.006 | printed | variable parameters of Example 6 in text.md |
| m_2 | magnification | position 2 | -0.7 |  | 0.0028 | printed | variable parameters of Example 6 in text.md |
| m_3 | magnification | position 3 | -2.32 |  | 0.00928 | printed | variable parameters of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field stands in table 1 of the patent, in the line ".epsilon.", a misprint for the
  .omega. of condition (5), and holds for position 1. A ray traced at this angle meets the image
  within 2 percent of the largest image height that follows from two other lines of that table.
- The table was read by an AI from the text of the patent and traced before it was taken.
