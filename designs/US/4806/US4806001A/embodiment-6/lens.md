# Endoscope objective, 6 elements, 1 mm, f/3.058

- lens: US4806001A/embodiment-6
- source: US4806001A
- example: Embodiment 6 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.058
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.058, with a half field
of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.0196 | 0.3762 | 1.883 / 40.78 | element 1 |
| 2 | 1.111 | 1.5577 | air |  |
| 3 | 2.6673 | 1.1023 | 1.71736 / 29.51 | element 2 |
| 4 | -6.2168 | 0.0405 | air |  |
| 5 | infinity | 0.1308 | air | stop |
| 6 | 5.17 | 0.3762 | 1.6968 / 55.52 | element 3 |
| 7 | -1745.3945 | 0.0967 | air |  |
| 8 | 9.8513 | 0.7515 | 1.6968 / 55.52 | element 4 |
| 9 | -0.7846 | 0.301 | 1.80518 / 25.43 | element 5 |
| 10 | -1.2594 | 0.2851 | air |  |
| 11 | -1.0047 | 0.2591 | 1.72825 / 28.46 | element 6 |
| 12 | -1.4804 | 1.003 | air |  |
| 13 | infinity | 0.3762 | 1.51633 / 64.15 |  |
| 14 | infinity | -0.1168056 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 1.2009 for the height of the image at 70 degrees. The calculated height is
  1.1694 for an object at infinity and 1.1998 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
