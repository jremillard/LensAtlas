# Endoscope objective, 3 elements, 0.965 mm, f/3.993

- lens: US5223982A/embodiment-8
- source: US5223982A
- example: Embodiment 8 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.965
- f_number: 3.993
- half_field_deg: 67.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 0.965 mm at
f/3.993, with a half field of 67.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3738 | 1.883 / 40.78 | element 1 |
| 2 | 1.0287 | 1.0469 | air |  |
| 3 | 4.6383 | 1.051 | 1.883 / 40.78 | element 2 |
| 4 | -6.1647 | 0.6367 | air |  |
| 5 | 3.255 | 0.5606 | 1.72916 / 54.68 | element 3 |
| 6 | -2.2529 | 0.0184 | air |  |
| 7 | infinity | 0.6181 | 1.52 / 74 | stop |
| 8 | infinity | 0.028 | air |  |
| 9 | infinity | 0.3988 | 1.52287 / 59.89 |  |
| 10 | infinity | 0.7774 | air |  |
| 11 | infinity | 0.997 | 1.51633 / 64.15 |  |
| 12 | infinity | -0.03962931 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.965 | mm | 0.00386 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
