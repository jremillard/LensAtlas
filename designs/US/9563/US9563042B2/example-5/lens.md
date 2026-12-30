# Projection lens for a small mirror display (DMD), 6 elements, 1 mm, f/2.4

- lens: US9563042B2/example-5
- source: US9563042B2
- example: Example 5, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 12.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a small mirror display (DMD) by Fujifilm from the patent "Optical system and
optical apparatus". It has 6 elements with spherical surfaces only. The focal length is 1 mm at
f/2.4, with a half field of 12.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.7 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.39235 | 0.16 | 1.83481 / 42.72 |  |
| 2 | 5.74837 | 0.46 | air |  |
| 3 | 1.88546 | 0.06 | 1.497 / 81.54 |  |
| 4 | 0.36374 | 0.398 | air |  |
| 5 | infinity | 0.382 | air | stop |
| 6 | -0.87086 | 0.06 | 1.78472 / 25.68 |  |
| 7 | 4.4542 | 0.03 | air |  |
| 8 | -3.69923 | 0.204 | 1.618 / 63.33 |  |
| 9 | -0.75516 | 0.006 | air |  |
| 10 | 3.99746 | 0.262 | 1.497 / 81.54 |  |
| 11 | -0.84768 | 0.006 | air |  |
| 12 | 1.94098 | 0.167 | 1.6968 / 55.53 |  |
| 13 | -5.78046 | 0.18 | air |  |
| 14 | infinity | 1.168 | 1.63854 / 55.38 | plane plate, prism or filter |
| 15 | infinity | 0.326 | air |  |
| 16 | infinity | 0.066 | 1.51633 / 64.14 | plane plate, prism or filter |
| 17 | infinity | 0.04 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers hold for a distance of 8.7 to the screen (the text gives it with Example 1 for all
  examples). The focal length is that of the patent, 1.
- The patent scales all lengths so that the focal length is 1.
- The long glass block stands for the prism.
- The table was read by an AI from the text of the patent and traced before it was taken.
