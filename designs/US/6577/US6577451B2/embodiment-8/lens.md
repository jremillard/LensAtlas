# Rear converter behind a telephoto lens, 15 elements, 1.6999 mm, f/5.43968

- lens: US6577451B2/embodiment-8
- source: US6577451B2
- example: Embodiment 8, in text.md
- type: converter lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.6999
- f_number: 5.43968
- half_field_deg: 7.8
- wavelength_um: 0.5461
- reading: AI

## Description

A main lens with nine elements and a rear converter by Fuji Photo Optical that makes its focal
length 1.6999 times longer. It is meant for cameras with medium-format film. 15 elements, all
surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.42343 | 0.07107 | 1.77621 / 49.6 | element 1 |
| 2 | 3.85964 | 0.0016 | air |  |
| 3 | 0.30558 | 0.054 | 1.49845 / 81.6 | element 2 |
| 4 | 0.94549 | 0.00973 | air |  |
| 5 | 2.15041 | 0.02033 | 1.69416 / 31.2 | element 3 |
| 6 | 0.23598 | 0.02393 | air |  |
| 7 | 0.42167 | 0.03333 | 1.49845 / 81.6 | element 4 |
| 8 | 1.928 | 0.03327 | air |  |
| 9 | -7.90178 | 0.012 | 1.67380 / 57.2 | element 5 |
| 10 | 0.1667 | 0 | air |  |
| 11 | 0.1667 | 0.02667 | 1.83932 / 37.2 | element 6 |
| 12 | 0.27822 | 0.25294 | air |  |
| 13 | 0.80694 | 0.04 | 1.56433 / 45.3 | element 7 |
| 14 | -0.49884 | 0.03713 | air |  |
| 15 | -0.22037 | 0.01333 | 1.72538 / 34.7 | element 8 |
| 16 | -2.21253 | 0.0032 | air |  |
| 17 | -1.32331 | 0.06347 | 1.77621 / 49.6 | element 9 |
| 18 | -0.25914 | 0.10667 | air |  |
| 19 | 0.66703 | 0.01333 | 1.82017 / 46.4 | converter, element 10 |
| 20 | 0.18142 | 0 | air |  |
| 21 | 0.18142 | 0.07333 | 1.59667 / 35.3 | converter, element 11 |
| 22 | -0.54974 | 0.03999 | air |  |
| 23 | -0.64761 | 0.01533 | 1.88815 / 40.8 | converter, element 12 |
| 24 | 0.6542 | 0.05878 | air |  |
| 25 | -0.24917 | 0.01533 | 1.88815 / 40.8 | converter, element 13 |
| 26 | -0.64455 | 0.00333 | air |  |
| 27 | 1.02975 | 0.08451 | 1.52033 / 58.6 | converter, element 14 |
| 28 | -0.21433 | 0 | air |  |
| 29 | -0.21433 | 0.02 | 1.88815 / 40.8 | converter, element 15 |
| 30 | -0.26515 | 0.41666 | air | converter, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6999 | mm | 0.0068 | printed | Tables 1 and 9 in text.md |
| bf | back focal distance |  | 0.41666 | mm | 0.002 | printed | Tables 1 and 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The main lens is surfaces 1 to 18 (table 1), the converter surfaces 19 to 30 (table 9). The space
  between them is d0 of table 9.
- The printed focal length of the converter alone, -1.1089, follows from its table.
- All lengths are given for a main lens with a focal length of 1. The text names 150 mm for film of
  4.5 x 6 cm and 200 mm for 6 x 8 cm.
- The focal length of both together is the printed magnification, 1.6999. The F-number is that of
  the main lens, 3.2, times the magnification. The half field is calculated: 13.1 degrees are
  printed for the main lens alone, and the same picture behind a lens 1.6999 times longer covers 7.8
  degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
