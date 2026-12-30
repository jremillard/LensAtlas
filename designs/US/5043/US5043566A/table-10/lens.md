# Laser scanning lens, 6 elements, 151.207 mm, f/6

- lens: US5043566A/table-10
- source: US5043566A
- example: Table 10 (f-theta lens 500), in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 151.207
- f_number: 6
- half_field_deg: 20
- wavelength_um: 0.86
- reading: program

## Description

A laser scanning lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Monitor mechanism for
use with a scanning optical apparatus with composite drawing a monitoring beams". It has 6 elements
with spherical surfaces only. The focal length is 151.207 mm at f/6, with a half field of 20
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.86 um.

## System

- Object at infinity.
- Stop: 94.03 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -63.45 | 14 | 1.80593 | element 1 |
| 2 | -155.86 | 6.83 | air |  |
| 3 | -155 | 24.75 | 1.80593 | element 2 |
| 4 | -96.016 | 1.54 | air |  |
| 5 | -487.37 | 21.7 | 1.80593 | element 3 |
| 6 | -192.98 | 1.5 | air |  |
| 7 | 684.351 | 20.2 | 1.80593 | element 4 |
| 8 | -684.351 | 1.5 | air |  |
| 9 | 200 | 22 | 1.80593 | element 5 |
| 10 | 312.4 | 24.4 | air |  |
| 11 | 173.534 | 30 | 1.80593 | element 6 |
| 12 | 126.66 | 24 | air |  |
| 13 | infinity | 28 | 1.79807 |  |
| 14 | infinity | 86.357246 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 151.207 | mm | 0.605 | printed | lens table of Lens F in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror. The same lens is variable example 7 in US5055663A, where the laser
  line is 488 nm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
