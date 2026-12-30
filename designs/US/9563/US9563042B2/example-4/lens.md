# Projection lens for a small mirror display (DMD), 6 elements, 1 mm, f/2.4

- lens: US9563042B2/example-4
- source: US9563042B2
- example: Example 4, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 13.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for a small mirror display (DMD) by Fujifilm from the patent "Optical system and
optical apparatus". It has 6 elements with spherical surfaces only. The focal length is 1 mm at
f/2.4, with a half field of 13.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.7 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.36839 | 0.138 | 1.76182 / 26.52 |  |
| 2 | 6.00084 | 0.239 | air |  |
| 3 | 0.8325 | 0.064 | 1.48749 / 70.24 |  |
| 4 | 0.37825 | 0.361 | air |  |
| 5 | infinity | 0.217 | air | stop |
| 6 | -0.66549 | 0.159 | 1.84666 / 23.78 |  |
| 7 | 3.94081 | 0.028 | air |  |
| 8 | -3.33129 | 0.249 | 1.71299 / 53.87 |  |
| 9 | -0.74639 | 0.128 | air |  |
| 10 | 7.82867 | 0.278 | 1.497 / 81.54 |  |
| 11 | -0.85917 | 0.006 | air |  |
| 12 | 1.83648 | 0.178 | 1.63854 / 55.38 |  |
| 13 | -10.27199 | 0.191 | air |  |
| 14 | infinity | 1.242 | 1.63854 / 55.38 | plane plate, prism or filter |
| 15 | infinity | 0.347 | air |  |
| 16 | infinity | 0.07 | 1.51633 / 64.14 | plane plate, prism or filter |
| 17 | infinity | 0.049 | air |  |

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
