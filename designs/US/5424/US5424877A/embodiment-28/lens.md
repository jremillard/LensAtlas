# Endoscope objective, 7 elements, 1 mm, f/6.25

- lens: US5424877A/embodiment-28
- source: US5424877A
- example: Embodiment 28, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/6.25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 17.7462 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.8429.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2218 | 1.7682 / 71.79 | element 1 |
| 2 | 6.346 | 0.213 | air |  |
| 3 | infinity | 0.1775 | 1.8044 / 39.58 | element 2 |
| 4 | 0.596 | 0.2662 | air |  |
| 5 | infinity | 1.6546 | 1.788 / 47.43 |  |
| 6 | infinity | 2.6693 | 1.788 / 47.38 | element 3, stop |
| 7 | -2.2567 | 0.0913 | air |  |
| 8 | 5.0192 | 1.2513 | 1.6516 / 58.52 | element 4 |
| 9 | -1.4776 | 0.9169 | 1.84666 / 23.78 | element 5 |
| 10 | -3.6779 | 1.5384 | air |  |
| 11 | -1.8376 | 0.5202 | 1.78472 / 25.71 | element 6 |
| 12 | -2.9083 | 0.9106 | 1.7859 / 44.18 | element 7 |
| 13 | -2.4023 | 1.93498 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the image distance for the printed object distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
