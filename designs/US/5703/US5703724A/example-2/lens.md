# Endoscope objective, 0.5 mm, F/5.6, 118 degrees, four single lenses

- lens: US5703724A/example-2
- source: US5703724A
- example: Example 2, table II in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.5
- f_number: 5.6
- half_field_deg: 58.75
- wavelength_um: 0.5876
- reading: AI

## Description

A tiny objective for the tip of an endoscope, by Fuji Photo Film. It has a strong negative lens in
front of the stop and only single lenses. The space behind the lens is long enough for a prism that
turns the light by 90 degrees to the sensor. From the patent "Objective lens system for endoscope".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4.2625 from surface 1.
- Stop: surface 4.
- F-number 5.6 (focal length divided by entrance pupil diameter).
- Half field: 58.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2486 | 1.83500 / 42.6 |  |
| 2 | 0.3816 | 0.1422 | air |  |
| 3 | 3.3087 | 1.0044 | 1.80518 / 25.4 |  |
| 4 | infinity | 0.0355 | air | stop |
| 5 | infinity | 0.4263 | 1.69680 / 55.6 |  |
| 6 | -0.7028 | 0.0711 | air |  |
| 7 | 2.3647 | 0.4263 | 1.69680 / 55.6 |  |
| 8 | -9.3143 | 1.2342 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.0035 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the full angle of view, 117.5 degrees, and an image diameter of 0.91644 mm. A
  ray at half this angle through the center of the stop lands at 0.4582 mm from the axis
  (calculated).
- The picture lies 1.234 mm behind the last surface (calculated from the printed object distance).
- The angle is printed as "117030". It is read as 117 degrees 30 minutes.
- The table was read by an AI from the text of the patent and traced before it was taken.
