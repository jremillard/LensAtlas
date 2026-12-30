# Infrared lens, 4 elements, 22.1 mm, f/1.2

- lens: US5909307A/embodiment-1
- source: US5909307A
- example: Embodiment 1, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 22.1
- f_number: 1.2
- half_field_deg: not given
- wavelength_um: 4
- reading: program

## Description

An infrared lens by Nikon Corporation from the patent "Optical system for infrared camera". It has 4
elements with spherical surfaces only. The focal length is 22.1 mm at f/1.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 4 um.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.00794 | 2.7265 | 3.4289 / 11 | element 1 |
| 2 | 18.59025 | 20.40119 | air |  |
| 3 | 46.40703 | 3.93443 | 3.4289 / 21 | element 2 |
| 4 | 102.36733 | 4.1196 | air |  |
| 5 | infinity | 13.11475 | air | stop |
| 6 | 46.49888 | 1.63934 | 4.0255 / 22 | element 3 |
| 7 | 26.31279 | 1.96721 | air |  |
| 8 | 42.99842 | 4.09836 | 3.4289 / 23 | element 4 |
| 9 | -185.53307 | 5.65 | air |  |
| 10 | infinity | 3 | 3.4289 |  |
| 11 | infinity | 3.2 | air |  |
| 12 | infinity | 15.65748 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.1 | mm | 0.0884 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The indices at 3 and 5 micrometers are printed too: silicon 3.4360 and 3.4256, germanium 4.0446
  and 4.01705.
- The diameters are printed: stop 29.50 mm, cold shield (surface 12) 14.32 mm.
