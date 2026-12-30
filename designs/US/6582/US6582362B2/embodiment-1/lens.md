# Endoscope objective, 7 elements, 1.01 mm, f/12.29

- lens: US6582362B2/embodiment-1
- source: US6582362B2
- example: First Embodiment in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.01
- f_number: 12.29
- half_field_deg: 67.345
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of an endoscope that can look at tissue from very near. Instead of moving a
lens, it changes the voltage on a layer of liquid crystal.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10.8 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.345 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1621 | 1.883 / 40.78 | element 1 |
| 2 | 0.4866 | 0.4764 | air |  |
| 3 | 2.6185 | 1.1178 | 1.72916 / 54.68 | element 2 |
| 4 | -1.033 | 0.0322 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.054 | 1.74 / 28.28 | plate |
| 7 | infinity | 0.0178 | 1.62 / 20 | liquid crystal, element 3 |
| 8 | -1.8909 | 0.1351 | 1.56384 / 60.67 | element 4 |
| 9 | 1.8909 | 0.0178 | 1.62 / 20 | liquid crystal, element 5 |
| 10 | infinity | 0.054 | 1.74 / 28.28 | plate |
| 11 | infinity | 0.0162 | air |  |
| 12 | infinity | 0.2161 | 1.52287 / 59.89 | plate |
| 13 | infinity | 0.0162 | air |  |
| 14 | infinity | 0.335 | 1.51399 / 75 | plate |
| 15 | infinity | 0.3241 | air |  |
| 16 | 4.1441 | 0.7982 | 1.72916 / 54.68 | element 6 |
| 17 | -0.8104 | 0.1719 | 1.80518 / 25.42 | element 7 |
| 18 | -116.1002 | 0.0614 | air |  |
| 19 | infinity | 0.2161 | 1.52287 / 59.89 | plate |
| 20 | infinity | 0.5272 | air |  |
| 21 | infinity | 0.3782 | 1.51633 / 64.15 | plate |
| 22 | infinity | 0.7675 | 1.52287 / 59.89 | plate |
| 23 | infinity | 0.02224025 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.01 | mm | 0.006 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the image height is 1 mm.
- In the near setting (f = 0.84, object at 1.08) the voltage on the liquid crystal changes its
  index. The patent does not print the new index, so only the normal setting is given.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the Abbe number of surface 22 is 59.89, not 56.89. The patent prints
  56.89. The other lenses of this patent print 59.89 for the same index. Of 41 patents in LensAtlas
  with this index, 28 print an Abbe number within 0.25 of 59.89.
