# Endoscope objective, 10 elements, 1 mm

- lens: US4721372A/embodiment-3
- source: US4721372A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- numerical_aperture: 0.5
- half_field_deg: not given
- magnification: -40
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

- Object at a distance of 0.133724 from surface 1.
- Stop: 0.587 behind surface 12, the middle of the space.
- Numerical aperture at the object 0.5.
- Field: image heights up to 1.4176.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.006 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.9168 | air |  |
| 3 | -3.4978 | 0.6996 | 1.72916 / 54.68 | element 1 |
| 4 | -2.3121 | 0.1337 | air |  |
| 5 | 7.486 | 1.1114 | 1.497 / 81.61 | element 2 |
| 6 | -4.8326 | 0.403 | air |  |
| 7 | 5.9694 | 1.4327 | 1.43389 / 95.15 | element 3 |
| 8 | -3.2278 | 0.4307 | 1.64769 / 33.8 | element 4 |
| 9 | -5.5916 | 0.4042 | air |  |
| 10 | 3.934 | 1.2198 | 1.497 / 81.61 | element 5 |
| 11 | -5.3503 | 0.4952 | 1.74077 / 27.79 | element 6 |
| 12 | 9.0002 | 1.1745 | air |  |
| 13 | -4.3317 | 0.1855 | 1.71736 / 29.51 | element 7 |
| 14 | 1.7362 | 0.7429 | 1.497 / 81.61 | element 8 |
| 15 | 14.1672 | 0.1337 | air |  |
| 16 | 2.0963 | 1.1649 | 1.7618 / 27.11 | element 9 |
| 17 | -1.7501 | 0.7362 | 1.6935 / 53.23 | element 10 |
| 18 | 1.2259 | 38.5559 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| m | magnification |  | -40 |  | 0.16 | printed | lens table |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A contact microscope for endoscopes: the front of the cover glass touches the tissue. The object
  distance is calculated from the printed magnification. The text puts the pupil between the fourth
  and the fifth component.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
