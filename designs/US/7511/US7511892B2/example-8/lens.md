# Magnifying endoscope objective, 8 elements, up to 2.55 times

- lens: US7511892B2/example-8
- source: US7511892B2
- example: Example 8, tables 18 and 19, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.039 to 1.228
- f_number: 6.56 to 9.45
- half_field_deg: 63.64
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Image-acquisition optical
system". It shows a normal wide-angle view, and by moving two or three groups it becomes a small
microscope that sees tissue in close contact at 2.55 times. It has 8 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.64 degrees at the weakest magnification.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d8 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1.039 | 6.56 | 15.2 | 1.519 | 0.387 | 0.514 |
| 2 | 1.699 | 9.53 | 2.4 | 0.325 | 0.869 | 1.226 |
| 3 | 1.228 | 9.45 | 0.03 | 0.163 | 0.191 | 2.066 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.78 | element 1 |
| 2 | 1.0723 | 1.276 | air |  |
| 3 | infinity | 0.38 | 1.52287 / 59.89 | filter plate |
| 4 | infinity | 0.591 | air |  |
| 5 | 3.6296 | 0.55 | 1.72916 / 54.68 | element 2 |
| 6 | -2.1059 | 0.058 | air |  |
| 7 | -2.2092 | 0.2 | 1.69895 / 30.13 | element 3 |
| 8 | 1.8163 | d8 | air |  |
| 9 | 3.0143 | 0.449 | 1.77250 / 49.60 | element 4 |
| 10 | -3.2808 | d10 | air |  |
| 11 | 2.1665 | 0.35 | 1.88300 / 40.76 | element 5 |
| 12 | 8.4246 | 0.06 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -1.3735 | 0.18 | 1.84666 / 23.78 | element 6 |
| 15 | 4.4844 | 0.495 | air |  |
| 16 | 1.7886 | 0.193 | 1.92286 / 18.90 | element 7 |
| 17 | 1.1613 | 0.328 | air |  |
| 18 | 1.849 | 0.88 | 1.88300 / 40.76 | element 8 |
| 19 | infinity | 0.683 | air |  |
| 20 | infinity | 0.4 | 1.51400 / 75.00 | filter plate |
| 21 | infinity | 0.2 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.14 | filter plate |
| 23 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.039 | mm | 0.00416 | printed | lens table of Example 8, tables 18 and 19 in text.md |
| f_2 | focal length | position 2 | 1.699 | mm | 0.0068 | printed | lens table of Example 8, tables 18 and 19 in text.md |
| f_3 | focal length | position 3 | 1.228 | mm | 0.00491 | printed | lens table of Example 8, tables 18 and 19 in text.md |
| m_1 | magnification | position 1 | -0.06 |  | 0.006 | printed | variable parameters of Example 8 in text.md |
| m_2 | magnification | position 2 | -0.6 |  | 0.0024 | printed | variable parameters of Example 8 in text.md |
| m_3 | magnification | position 3 | -2.55 |  | 0.0102 | printed | variable parameters of Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space, from the cover glass to the image, has only its name in the table and no number.
  The printed magnifications and focus follow with 0 mm.
- The half field stands in table 1 of the patent, in the line ".epsilon.", a misprint for the
  .omega. of condition (5), and holds for position 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
