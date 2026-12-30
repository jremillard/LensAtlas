# Infrared lens, 4 elements, 22.1 mm, f/1.2

- lens: US5909307A/embodiment-3
- source: US5909307A
- example: Embodiment 3, in text.md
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
| 1 | 29.6273 | 1.63704 | 3.4289 / 11 | element 1 |
| 2 | 20.54536 | 15.74517 | air |  |
| 3 | 55.30329 | 3.92889 | 3.4289 / 21 | element 2 |
| 4 | 183.22619 | 9.59749 | air |  |
| 5 | infinity | 11.45926 | air | stop |
| 6 | 53.34184 | 1.63704 | 4.0255 / 22 | element 3 |
| 7 | 29.04873 | 1.96444 | air |  |
| 8 | 46.74973 | 4.09259 | 3.4289 / 23 | element 4 |
| 9 | -132.10676 | 5.61424 | air |  |
| 10 | infinity | 3 | 3.4289 |  |
| 11 | infinity | 3.2 | air |  |
| 12 | infinity | 15.65747 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.1 | mm | 0.0884 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The indices at 3 and 5 micrometers are printed too: silicon 3.4360 and 3.4256, germanium 4.0446
  and 4.01705.
- The diameters are printed: stop 31.76 mm, cold shield (surface 12) 14.32 mm.
