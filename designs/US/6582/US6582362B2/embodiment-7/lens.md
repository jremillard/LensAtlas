# Endoscope objective, 11 elements, 1.1 mm, f/11.01

- lens: US6582362B2/embodiment-7
- source: US6582362B2
- example: Seventh Embodiment in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.1
- f_number: 11.01
- half_field_deg: 54.95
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

- Object at a distance of 10.6 from surface 1.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2701 | 1.883 / 40.78 | element 1 |
| 2 | 0.552 | 0.3339 | air |  |
| 3 | infinity | 0.2161 | 1.52287 / 59.89 | plate |
| 4 | infinity | 0.0982 | air |  |
| 5 | 1.8909 | 0.2701 | 1.883 / 40.76 | element 2 |
| 6 | infinity | 0.0124 | 1.524 / 30.2 | liquid crystal, element 3 |
| 7 | -5.4025 | 0.1351 | 1.56384 / 60.67 | element 4 |
| 8 | 5.4025 | 0.0124 | 1.524 / 30.2 | liquid crystal, element 5 |
| 9 | infinity | 0.054 | 1.74 / 28.28 | plate |
| 10 | infinity | 0 | air |  |
| 11 | infinity | 0.054 | 1.74 / 28.28 | plate |
| 12 | infinity | 0.0124 | 1.524 / 30.2 | liquid crystal, element 6 |
| 13 | -5.4025 | 0.1351 | 1.56384 / 60.67 | element 7 |
| 14 | 5.4025 | 0.0124 | 1.524 / 30.2 | liquid crystal, element 8 |
| 15 | infinity | 0.4118 | 1.883 / 40.76 | element 9 |
| 16 | -1.2651 | 0.073 | air |  |
| 17 | infinity | 0.2161 | 1.52287 / 59.89 | plate |
| 18 | infinity | 0.0162 | air |  |
| 19 | infinity | 0.335 | 1.51399 / 75 | plate |
| 20 | infinity | 0.223 | air |  |
| 21 | 7.9626 | 0.7982 | 1.755 / 52.32 | element 10 |
| 22 | -0.774 | 0.242 | 1.84666 / 23.78 | element 11 |
| 23 | infinity | 0.6194 | air |  |
| 24 | infinity | 0 | air |  |
| 25 | infinity | 0.5402 | 1.51633 / 64.15 | plate |
| 26 | infinity | 0.6753 | 1.52287 / 59.89 | plate |
| 27 | infinity | -0.021115 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.1 | mm | 0.006 | printed | Seventh Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the image height is 1 mm.
- In the near setting (f = 0.95, object at 1.3) the voltage on the liquid crystal changes its index.
  The patent does not print the new index, so only the normal setting is given.
- The table was read by an AI from the text of the patent and traced before it was taken.
