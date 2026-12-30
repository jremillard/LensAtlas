# Endoscope objective, 0.5 mm, F/5.6, 119 degrees, four single lenses

- lens: US5703724A/example-4
- source: US5703724A
- example: Example 4, table IV in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.5
- f_number: 5.6
- half_field_deg: 59.617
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

- Object at a distance of 4.2878 from surface 1.
- Stop: surface 4.
- F-number 5.6 (focal length divided by entrance pupil diameter).
- Half field: 59.6167 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.2005 | 0.2501 | 1.88300 / 41.0 |  |
| 2 | 0.3785 | 0.2302 | air |  |
| 3 | 111.4488 | 1.0768 | 1.80518 / 25.4 |  |
| 4 | infinity | 0.0357 | air | stop |
| 5 | infinity | 0.4623 | 1.69680 / 55.6 |  |
| 6 | -0.7769 | 0.0948 | air |  |
| 7 | 3.2396 | 0.4535 | 1.69680 / 55.6 |  |
| 8 | -6.6209 | 0.5 | air |  |
| 9 | infinity | 1.5 | 1.55920 / 53.9 | prism, unfolded |
| 10 | infinity | 0.105 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.0035 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the full angle of view, 119.2 degrees, and an image diameter of 0.92188 mm. A
  ray at half this angle through the center of the stop lands at 0.4614 mm from the axis
  (calculated).
- The picture lies 0.105 mm behind the last surface (calculated from the printed object distance).
- The text of the first example says that the sensor is glued to the prism. Here the picture lies
  0.1 mm behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
