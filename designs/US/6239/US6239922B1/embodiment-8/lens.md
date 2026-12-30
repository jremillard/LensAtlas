# Endoscope objective, 2 elements, 1.98 mm, f/4.7

- lens: US6239922B1/embodiment-8
- source: US6239922B1
- example: Embodiment 8 (Table 8), in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.98
- f_number: 4.7
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens". It has 2 elements with
spherical surfaces only. The focal length is 1.98 mm at f/4.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 12.398 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.883 / 40.76 |  |
| 2 | infinity | 1 | 1.883 / 40.76 |  |
| 3 | infinity | 0.05 | air |  |
| 4 | 1.5896 | 1.2382 | 1.883 / 40.76 | element 1 |
| 5 | 1.3113 | 0.0492 | air |  |
| 6 | infinity | 0.03 | air | stop |
| 7 | infinity | 0.35 | 1.51633 / 40.76 |  |
| 8 | infinity | 0.05 | air |  |
| 9 | infinity | 0.35 | 1.51633 / 64.14 |  |
| 10 | infinity | 0.03 | air |  |
| 11 | infinity | 0.3974 | 1.883 / 64.14 | element 2 |
| 12 | -1.2362 | 0.4069 | air |  |
| 13 | infinity | 1 | 1.494 / 75 |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.98 | mm | 0.00792 | printed | lens table of Embodiment 8 (Table 8) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated. The patent prints no object distance, but it puts the image on the
  last surface (distance 0.0000). That is so for an object 12.398 mm in front of surface 1.
- Field: the patent prints an image height of 0.9 mm and no angle.
- The Abbe numbers of surfaces 7 (40.76) and 11 (64.14) are those of the other glass in each case,
  so they look exchanged. They are kept as printed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
