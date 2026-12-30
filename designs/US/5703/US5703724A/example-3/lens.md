# Endoscope objective, 0.5 mm, F/5.6, 91 degrees, four single lenses

- lens: US5703724A/example-3
- source: US5703724A
- example: Example 3, table III in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.5
- f_number: 5.6
- half_field_deg: 45.45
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

- Object at a distance of 3.5528 from surface 1.
- Stop: surface 4.
- F-number 5.6 (focal length divided by entrance pupil diameter).
- Half field: 45.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.9586 | 0.2072 | 1.88300 / 41.0 |  |
| 2 | 0.338 | 0.1189 | air |  |
| 3 | 4.1222 | 0.9816 | 1.80518 / 25.4 |  |
| 4 | infinity | 0.0296 | air | stop |
| 5 | infinity | 0.3558 | 1.69680 / 55.6 |  |
| 6 | -0.6681 | 0.0602 | air |  |
| 7 | 2.8365 | 0.356 | 1.62041 / 60.3 |  |
| 8 | -4.022 | 1.3957 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.0035 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the full angle of view, 90.9 degrees, and an image diameter of 0.76348 mm. A ray
  at half this angle through the center of the stop lands at 0.3820 mm from the axis (calculated).
- The picture lies 1.396 mm behind the last surface (calculated from the printed object distance).
- The table was read by an AI from the text of the patent and traced before it was taken.
