# Endoscope objective, 10 elements, 1 mm

- lens: US4721372A/embodiment-1
- source: US4721372A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- numerical_aperture: 0.5
- half_field_deg: not given
- magnification: -27.42
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 10 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 0.001435 from surface 1.
- Stop: 0.644 behind surface 12, the middle of the space.
- Numerical aperture at the object 0.5.
- Field: image heights up to 1.3435.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.385 | 1.51633 / 64.15 |  |
| 2 | infinity | 1.7313 | air |  |
| 3 | -3.7978 | 0.7756 | 1.755 / 52.33 | element 1 |
| 4 | -2.5512 | 0.1662 | air |  |
| 5 | 7.9003 | 1.662 | 1.497 / 81.61 | element 2 |
| 6 | -4.9723 | 0.4571 | air |  |
| 7 | 6.8767 | 1.662 | 1.43389 / 95.15 | element 3 |
| 8 | -3.4598 | 0.6925 | 1.64769 / 33.8 | element 4 |
| 9 | -6.7756 | 0.4155 | air |  |
| 10 | 3.9211 | 1.2742 | 1.497 / 81.61 | element 5 |
| 11 | -5.464 | 0.554 | 1.74077 / 27.79 | element 6 |
| 12 | 10.0734 | 1.2881 | air |  |
| 13 | -4.0748 | 0.4155 | 1.71736 / 29.51 | element 7 |
| 14 | 1.8283 | 0.831 | 1.497 / 81.61 | element 8 |
| 15 | 7.9155 | 0.1385 | air |  |
| 16 | 2.1662 | 1.3158 | 1.7618 / 27.11 | element 9 |
| 17 | -1.795 | 0.8033 | 1.6935 / 53.23 | element 10 |
| 18 | 1.2922 | 25.8664 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| m | magnification |  | -27.42 |  | 0.11 | printed | lens table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A contact microscope for endoscopes: the front of the cover glass touches the tissue. The object
  distance is calculated from the printed magnification. The text puts the pupil between the fourth
  and the fifth component.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
