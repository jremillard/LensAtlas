# Endoscope objective, 4 elements, 1.506 mm, f/2.5

- lens: US4042295A/embodiment-2
- source: US4042295A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity and finite
- focal_length_mm: 1.506
- f_number: 2.5
- half_field_deg: 27.69
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Inc. from the patent "Retrofocus-type objective for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1.506 mm at f/2.5,
with a half field of 27.69 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d6 | d11 |
|---|---|---|---|---|---|---|
| 1 | 1.506 | 2.5 | 27.69165 | infinity | 1.424 | 3.331 |
| 2 | not given | 2.5 | not given | 15 | 1.2 | 3.555 |
| 3 | not given | 2.5 | not given | 7 | 0.912 | 3.843 |
| 4 | not given | 2.5 | not given | 5 | 0.62 | 4.135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51633 / 64.1 | element 1 |
| 2 | 1.392 | 0.4 | air |  |
| 3 | infinity | 2.4 | 1.8061 / 40.8 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | infinity | 2.2 | 1.8061 / 40.8 |  |
| 6 | infinity | d6 | air | stop |
| 7 | infinity | 1 | 1.6968 / 55.7 | element 2 |
| 8 | -4.09 | 0.2 | air |  |
| 9 | 3.902 | 1.5 | 1.62041 / 60.3 | element 3 |
| 10 | -2.19 | 0.5 | 1.78472 / 25.7 | element 4 |
| 11 | -6.541 | d11 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.506 | mm | 0.00602 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- fB = 2.901, which does not follow from the table.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent says that t1, which is the thickness d6, is measured from the stop.
