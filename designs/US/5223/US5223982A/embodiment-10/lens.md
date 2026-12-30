# Endoscope objective, 3 elements, 1.001 mm, f/3.833

- lens: US5223982A/embodiment-10
- source: US5223982A
- example: Embodiment 10 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.001
- f_number: 3.833
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1.001 mm at
f/3.833, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4984 | 1.883 / 40.78 | element 1 |
| 2 | 1.2048 | 0.5708 | air |  |
| 3 | infinity | 0.6431 | 1.51633 / 64.15 |  |
| 4 | infinity | 0.0322 | air |  |
| 5 | 1.3 | 0.7464 | 1.51728 / 69.56 | element 2 |
| 6 | -3.0866 | 0.2912 | air |  |
| 7 | infinity | 0.9419 | 1.51728 / 69.56 | element 3, stop |
| 8 | -1.0736 | 0.5266 | air |  |
| 9 | infinity | 1.6077 | 1.51633 / 64.15 |  |
| 10 | infinity | -0.05386939 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.001 | mm | 0.004 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
