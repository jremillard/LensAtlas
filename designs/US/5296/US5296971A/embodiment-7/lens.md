# Endoscope objective, 4 elements, 1 mm, f/3.837

- lens: US5296971A/embodiment-7
- source: US5296971A
- example: Embodiment 7 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.837
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/3.837,
with a half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3262 | 1.883 / 40.78 | element 1 |
| 2 | 0.6693 | 0.4464 | air |  |
| 3 | 1.9291 | 1.3759 | 1.64 / 60.09 | element 2 |
| 4 | -1.2433 | 0.0858 | air |  |
| 5 | infinity | 0.3433 | 1.52287 / 59.89 | stop |
| 6 | infinity | 0.0258 | air |  |
| 7 | infinity | 0.5298 | 1.52 / 74 |  |
| 8 | infinity | 0.0854 | air |  |
| 9 | 2.0799 | 0.897 | 1.6968 / 55.52 | element 3 |
| 10 | -0.8862 | 0.2259 | 1.84666 / 23.78 | element 4 |
| 11 | -5.2775 | 0.0858 | air |  |
| 12 | infinity | 0.3433 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.5429 | air |  |
| 14 | infinity | 0.8584 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.08991649 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the filter behind the stop (surface 7) is missing in the text of the patent.
  0.5298 is calculated: it gives the printed focal length of 1, and the image height then agrees
  too.
- The patent prints IH = 0.8806 for the height of the image at 57 degrees. The calculated height is
  0.8545 for an object at infinity and 0.8823 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
