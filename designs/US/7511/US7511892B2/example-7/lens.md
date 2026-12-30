# Magnifying endoscope objective, 10 elements, up to 2.59 times

- lens: US7511892B2/example-7
- source: US7511892B2
- example: Example 7, tables 16 and 17, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.603 to 1.638
- f_number: 6.55 to 10.35
- half_field_deg: 62.39
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Image-acquisition optical
system". It shows a normal wide-angle view, and by moving two or three groups it becomes a small
microscope that sees tissue in close contact at 2.59 times. It has 10 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.39 degrees at the weakest magnification.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d7 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 1.603 | 6.55 | 20 | 0.14 | 4.546 | 1.011 |
| 2 | 2.003 | 6.99 | 2.08 | 1.36 | 3.326 | 1.011 |
| 3 | 1.638 | 10.35 | 0.077 | 2.786 | 0.184 | 2.727 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.36 | 1.88814 / 40.78 | element 1 |
| 2 | 1.1827 | 2.328 | air |  |
| 3 | 8.5962 | 1.38 | 1.48915 / 70.23 | element 2 |
| 4 | -2.8362 | 0.12 | air |  |
| 5 | 4.1544 | 0.2 | 2.01169 / 28.27 | element 3 |
| 6 | 1.819 | 0.68 | 1.64254 / 60.08 | element 4 |
| 7 | -4.9515 | d7 | air |  |
| 8 | infinity | 0.14 | air | stop |
| 9 | -20.3306 | 0.155 | 1.60520 / 65.44 | element 5 |
| 10 | 1.227 | 0.258 | 1.69417 / 31.07 | element 6 |
| 11 | 2.505 | d11 | air |  |
| 12 | 16.1532 | 0.771 | 1.48915 / 70.23 | element 7 |
| 13 | -4.5944 | 0.02 | air |  |
| 14 | 3.8109 | 0.24 | 1.85504 / 23.78 | element 8 |
| 15 | 2.6212 | 1.24 | 1.49846 / 81.54 | element 9 |
| 16 | -15.5195 | d16 | air |  |
| 17 | 7.5027 | 0.42 | 1.93429 / 18.90 | element 10 |
| 18 | 4.3063 | 1.57 | air |  |
| 19 | infinity | 0.6 | 1.52498 / 59.89 | filter plate |
| 20 | infinity | 0.4 | air |  |
| 21 | infinity | 1 | 1.51825 / 64.14 | filter plate |
| 22 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.603 | mm | 0.00641 | printed | lens table of Example 7, tables 16 and 17 in text.md |
| f_2 | focal length | position 2 | 2.003 | mm | 0.00801 | printed | lens table of Example 7, tables 16 and 17 in text.md |
| f_3 | focal length | position 3 | 1.638 | mm | 0.00655 | printed | lens table of Example 7, tables 16 and 17 in text.md |
| m_1 | magnification | position 1 | -0.08 |  | 0.006 | printed | variable parameters of Example 7 in text.md |
| m_2 | magnification | position 2 | -0.63 |  | 0.00252 | printed | variable parameters of Example 7 in text.md |
| m_3 | magnification | position 3 | -2.59 |  | 0.0104 | printed | variable parameters of Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field stands in table 1 of the patent, in the line ".epsilon.", a misprint for the
  .omega. of condition (5), and holds for position 1. A ray traced at this angle meets the image
  within 2 percent of the largest image height that follows from two other lines of that table.
- The table was read by an AI from the text of the patent and traced before it was taken.
