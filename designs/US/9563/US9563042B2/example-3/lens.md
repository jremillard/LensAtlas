# Projection lens for a small mirror display (DMD), 6 elements, 1 mm, f/2.39

- lens: US9563042B2/example-3
- source: US9563042B2
- example: Example 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.39
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a small mirror display (DMD) by Fujifilm from the patent "Optical system and
optical apparatus". It has 6 elements with spherical surfaces only. The focal length is 1 mm at
f/2.39, with a half field of 13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.7 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.05316 | 0.168 | 1.834 / 37.16 |  |
| 2 | 3.76988 | 0.27 | air |  |
| 3 | 1.78319 | 0.062 | 1.56883 / 56.36 |  |
| 4 | 0.3722 | 0.418 | air |  |
| 5 | infinity | 0.368 | air | stop |
| 6 | -0.8532 | 0.095 | 1.78472 / 25.68 |  |
| 7 | 4.82589 | 0.03 | air |  |
| 8 | -3.87132 | 0.219 | 1.618 / 63.33 |  |
| 9 | -0.77547 | 0.006 | air |  |
| 10 | 4.20777 | 0.271 | 1.497 / 81.54 |  |
| 11 | -0.88174 | 0.006 | air |  |
| 12 | 1.94203 | 0.173 | 1.6968 / 55.53 |  |
| 13 | -7.54485 | 0.186 | air |  |
| 14 | infinity | 1.209 | 1.63854 / 55.38 | plane plate, prism or filter |
| 15 | infinity | 0.338 | air |  |
| 16 | infinity | 0.068 | 1.51633 / 64.14 | plane plate, prism or filter |
| 17 | infinity | 0.043 | air |  |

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
