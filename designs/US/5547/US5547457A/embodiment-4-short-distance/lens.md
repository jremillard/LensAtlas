# Endoscope objective, 6 elements, 0.999 mm

- lens: US5547457A/embodiment-4-short-distance
- source: US5547457A
- example: Embodiment 4, short object distance, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.999
- f_number: not given
- half_field_deg: 29.82
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements with spherical surfaces only. The focal length is 0.999 mm, with a
half field of 29.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 9.3406 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 29.822 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4246 | 1.883 / 40.78 | element 1 |
| 2 | 1.1221 | 0.5626 | air |  |
| 3 | 1.5106 | 0.7431 | 1.80518 / 25.43 | element 2 |
| 4 | infinity | 0.5308 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 15.2686 | 0.5308 | 1.51633 / 64.15 | element 3 |
| 7 | infinity | 0.3397 | air |  |
| 8 | infinity | 0.4565 | 1.883 / 40.78 | element 4 |
| 9 | -2.6879 | 0.2123 | air |  |
| 10 | 2.2622 | 0.8493 | 1.60311 / 60.7 | element 5 |
| 11 | -1.1741 | 0.3185 | 1.84666 / 23.78 | element 6 |
| 12 | -1.9554 | 0.3822 | air |  |
| 13 | infinity | 0.6369 | 1.51633 / 64.15 |  |
| 14 | infinity | 0.049 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.999 | mm | 0.006 | printed | lens table of Embodiment 4, short object distance in text.md |
| bf | paraxial image of the object from the last surface of the table |  | 0.049 | mm | 0.001 | printed | text.md, fB |
| ih | image height of the chief ray, magnitude | 29.822 deg | 0.4936 | mm | 0.002 | printed | text.md, image height |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
