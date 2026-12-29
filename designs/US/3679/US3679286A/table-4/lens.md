# Stereo microscope zoom objective, 8 elements

- lens: US3679286A/table-4
- source: US3679286A
- example: Table 4
- type: microscope zoom objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- magnification: 0.63 to 2
- wavelength_um: 0.5461
- reading: AI

## Description

A stereo microscope zoom objective from the patent "Zoom lens objective for stereoscopic vision
microscopes". It has 8 elements with spherical surfaces only. Object and image are both at finite
distances. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- The surfaces are in the order of the patent.

## System

- Object at a distance of 150.65 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 7.53 mm for
  drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | magnification | l1 | l2 | l3 |
|---|---|---|---|---|
| 1 | 0.63 | 4.97 | 66.35 | 3.24 |
| 2 | 2 | 29.61 | 13.31 | 31.64 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.912 | 2.5 | 1.7243 / 28.4 | element 1 |
| 2 | 20.113 | 5.5 | 1.5821 / 53.6 | element 2 |
| 3 | -84.93 | l1 | air |  |
| 4 | -30.839 | 2.5 | 1.7685 / 26.8 | element 3 |
| 5 | -15.399 | 1.5 | 1.5917 / 52.9 | element 4 |
| 6 | 42.963 | l2 | air |  |
| 7 | 46.007 | 1.5 | 1.7342 / 28.4 | element 5 |
| 8 | 22.01 | 3 | 1.5749 / 57.3 | element 6 |
| 9 | -62.106 | l3 | air |  |
| 10 | -95.429 | 1.5 | 1.5749 / 57.3 | element 7 |
| 11 | 150.205 | 1.5 | 1.7343 / 28.4 | element 8 |
| 12 | infinity | 172.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.63 |  | 0.005 | printed | text next to the table |
| image_1 | distance from the last surface of the table to the paraxial image | position 1 | 172.8 | mm | 0.691 | printed | last distance of the table |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 2 |  | 0.01 | printed | text next to the table |
| image_2 | distance from the last surface of the table to the paraxial image | position 2 | 172.8 | mm | 0.691 | printed | last distance of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius r7 is taken as +46.007 and r3 as -84.93, because the printed magnifications follow only
  then. The page is hard to read there.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
