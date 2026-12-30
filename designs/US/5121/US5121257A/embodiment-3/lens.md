# Reproduction lens, 7 elements, 100 mm, f/4.5

- lens: US5121257A/embodiment-3
- source: US5121257A
- example: Embodiment 3, in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 19.4
- magnification: -0.2205
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Lens for reading original". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field of
19.4 degrees. It is used at a magnification of -0.2205.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is at the e line too.

## System

- Object at a distance of 515.775 from surface 1.
- Stop: 5.14 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.649 | 13.28 | 1.83945 / 42.5 | element 1 |
| 2 | 80.119 | 4.56 | 1.65803 / 39.5 | element 2 |
| 3 | 25.382 | 1.39 | air |  |
| 4 | 41.454 | 1.92 | 1.61673 / 43.6 | element 3 |
| 5 | 16.008 | 5.84 | 1.49845 / 81.2 | element 4 |
| 6 | 104.852 | 10.28 | air |  |
| 7 | -65.482 | 3.7 | 1.49845 / 81.2 | element 5 |
| 8 | -25.526 | 1 | air |  |
| 9 | -19.493 | 3.5 | 1.72538 / 34.5 | element 6 |
| 10 | -211.659 | 15.33 | 1.88814 / 40.5 | element 7 |
| 11 | -32.649 | 89.29 | air |  |
| 12 | infinity | 1 | 1.51825 / 63.9 |  |
| 13 | infinity | 0.005016541 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification 0.2205 without a sign and no object distance. The object
  distance and the last thickness are calculated from it.
- Stop: the patent only says that it lies between the second and the third lens group.
- Index: The text says that the refractive index is at the e line.
