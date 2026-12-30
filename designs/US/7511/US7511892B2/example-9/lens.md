# Magnifying endoscope objective, 10 elements, up to 3.05 times

- lens: US7511892B2/example-9
- source: US7511892B2
- example: Example 9, tables 20 and 21, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.384 to 2.718
- f_number: 6.3 to 10.23
- half_field_deg: 54.51
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Image-acquisition optical
system". It shows a normal wide-angle view, and by moving two or three groups it becomes a small
microscope that sees tissue in close contact at 3.05 times. It has 10 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.51 degrees at the weakest magnification.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d7 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1.384 | 6.3 | 17.522 | 2.245 | 2.936 | 0.689 |
| 2 | 1.546 | 8.5 | 0.65 | 1.781 | 2.73 | 1.359 |
| 3 | 2.718 | 10.23 | 0.02 | 0.419 | 0.418 | 5.033 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.48 | 1.88814 / 40.78 | element 1 |
| 2 | 1.2121 | 1.042 | air |  |
| 3 | infinity | 0.43 | 1.52498 / 59.89 | filter plate |
| 4 | infinity | 0.282 | air |  |
| 5 | 2.6508 | 0.995 | 1.73234 / 54.68 | element 2 |
| 6 | -2.1247 | 0.226 | 1.70442 / 30.13 | element 3 |
| 7 | 1.8097 | d7 | air |  |
| 8 | 6.0358 | 0.746 | 1.77621 / 49.60 | element 4 |
| 9 | -2.6191 | 0.226 | 1.85504 / 23.78 | element 5 |
| 10 | -3.8066 | d10 | air |  |
| 11 | 3.141 | 0.791 | 1.88815 / 40.76 | element 6 |
| 12 | 18.8883 | 0.068 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -6.2159 | 0.204 | 1.93430 / 18.90 | element 7 |
| 15 | 1.3555 | 0.696 | 1.48915 / 70.23 | element 8 |
| 16 | 1.7117 | 0.313 | air |  |
| 17 | 2.4076 | 0.562 | 1.88815 / 40.76 | element 9 |
| 18 | 461.5298 | 0.145 | air |  |
| 19 | -7.4063 | 0.678 | 1.85504 / 23.78 | element 10 |
| 20 | -3.1809 | 0.271 | air |  |
| 21 | infinity | 0.6 | 1.51564 / 75.00 | filter plate |
| 22 | infinity | 0.2 | air |  |
| 23 | infinity | 0.4 | 1.51825 / 64.14 | filter plate |
| 24 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.384 | mm | 0.00554 | printed | lens table of Example 9, tables 20 and 21 in text.md |
| f_2 | focal length | position 2 | 1.546 | mm | 0.00618 | printed | lens table of Example 9, tables 20 and 21 in text.md |
| f_3 | focal length | position 3 | 2.718 | mm | 0.0109 | printed | lens table of Example 9, tables 20 and 21 in text.md |
| m_1 | magnification | position 1 | -0.07 |  | 0.006 | printed | variable parameters of Example 9 in text.md |
| m_2 | magnification | position 2 | -0.79 |  | 0.00316 | printed | variable parameters of Example 9 in text.md |
| m_3 | magnification | position 3 | -3.05 |  | 0.0122 | printed | variable parameters of Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space, from the cover glass to the image, has only its name in the table and no number.
  The printed magnifications and focus follow with 0 mm.
- The half field stands in table 1 of the patent, in the line ".epsilon.", a misprint for the
  .omega. of condition (5), and holds for position 1. A ray traced at this angle meets the image
  within 2 percent of the largest image height that follows from two other lines of that table.
- The table was read by an AI from the text of the patent and traced before it was taken.
