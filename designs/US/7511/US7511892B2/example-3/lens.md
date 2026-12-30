# Magnifying endoscope objective, 13 elements, up to 2.99 times

- lens: US7511892B2/example-3
- source: US7511892B2
- example: Example 3, tables 6 and 7, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1.343 to 1.313
- f_number: 6 to 7.8
- half_field_deg: 54.5
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope by Olympus from the patent "Image-acquisition optical
system". It shows a normal wide-angle view, and by moving two or three groups it becomes a small
microscope that sees tissue in close contact at 2.99 times. It has 13 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.5 degrees at the weakest magnification.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d13 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 1.343 | 6 | 15.55 | 0.28 | 0.05 | 3.25 |
| 2 | 1.598 | 7.54 | 1.76 | 0.56 | 0.42 | 2.6 |
| 3 | 1.313 | 7.8 | 0.02 | 2.62 | 0.56 | 0.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.28 | 1.88814 / 40.78 | element 1 |
| 2 | 1.1135 | 0.568 | air |  |
| 3 | infinity | 0.482 | 1.51564 / 75.00 | filter plate |
| 4 | infinity | 0.164 | air |  |
| 5 | -11.5354 | 1.199 | 1.48915 / 70.23 | element 2 |
| 6 | -1.5937 | 0.017 | air |  |
| 7 | -3.2477 | 0.735 | 1.48915 / 70.23 | element 3 |
| 8 | -1.1248 | 0.446 | 1.85504 / 23.78 | element 4 |
| 9 | -1.7087 | 0.016 | air |  |
| 10 | 17.6407 | 0.807 | 1.48915 / 70.23 | element 5 |
| 11 | -1.2021 | 0.2 | 2.01169 / 28.27 | element 6 |
| 12 | -1.7365 | 0.16 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -1.299 | 0.16 | 1.60520 / 65.44 | element 7 |
| 15 | 391.5031 | 0.589 | 1.70442 / 30.13 | element 8 |
| 16 | -1.5298 | d16 | air |  |
| 17 | -4.2334 | 0.2 | 1.56606 / 60.67 | element 9 |
| 18 | 2.0245 | d18 | air |  |
| 19 | 13.6209 | 1 | 1.49846 / 81.54 | element 10 |
| 20 | -3.4492 | 0.047 | air |  |
| 21 | 3.7872 | 0.612 | 1.48915 / 70.23 | element 11 |
| 22 | 12.6718 | 0.096 | air |  |
| 23 | 2.6412 | 1.325 | 1.48915 / 70.23 | element 12 |
| 24 | -9.4908 | 0.144 | air |  |
| 25 | -6.8639 | 0.327 | 1.93429 / 18.90 | element 13 |
| 26 | 3.2569 | 0.886 | air |  |
| 27 | infinity | 0.311 | 1.52498 / 59.89 | filter plate |
| 28 | infinity | 0.789 | air |  |
| 29 | infinity | 1.166 | 1.51825 / 64.14 | filter plate |
| 30 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.343 | mm | 0.00537 | printed | lens table of Example 3, tables 6 and 7 in text.md |
| f_2 | focal length | position 2 | 1.598 | mm | 0.00639 | printed | lens table of Example 3, tables 6 and 7 in text.md |
| f_3 | focal length | position 3 | 1.313 | mm | 0.00525 | printed | lens table of Example 3, tables 6 and 7 in text.md |
| m_1 | magnification | position 1 | -0.08 |  | 0.006 | printed | variable parameters of Example 3 in text.md |
| m_2 | magnification | position 2 | -0.6 |  | 0.0024 | printed | variable parameters of Example 3 in text.md |
| m_3 | magnification | position 3 | -2.99 |  | 0.012 | printed | variable parameters of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last space, from the cover glass to the image, has only its name in the table and no number.
  The printed magnifications and focus follow with 0 mm.
- The half field stands in table 1 of the patent, in the line ".epsilon.", a misprint for the
  .omega. of condition (5), and holds for position 1. A ray traced at this angle meets the image
  within 2 percent of the largest image height that follows from two other lines of that table.
- The table was read by an AI from the text of the patent and traced before it was taken.
