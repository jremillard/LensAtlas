# Endoscope objective, 6 elements, f/5.06

- lens: US8896940B2/example-1
- source: US8896940B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 5.06
- half_field_deg: 68.2
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by FUJIFILM Corporation from the patent "Objective optical system and
endoscope using same". It has 6 elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9998 | 0.25 | 1.883 / 40.8 | element 1 |
| 2 | 0.58 | 0.44 | air |  |
| 3 | infinity | 0.75 | 1.72825 / 28.5 | element 2 |
| 4 | -0.6452 | 0.25 | 1.883 / 40.8 | element 3 |
| 5 | infinity | 0.04 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | infinity | 0.73 | 1.51633 / 64.1 | element 4 |
| 8 | -0.9258 | 0.12 | air |  |
| 9 | 2.439 | 0.76 | 1.62041 / 60.3 | element 5 |
| 10 | -0.7143 | 0.27 | 2.10205 / 16.8 | element 6 |
| 11 | -1.1886 | 0.37 | air |  |
| 12 | infinity | 2 | 1.5592 / 53.9 | plane plate |
| 13 | infinity | 0.15 | 1.51633 / 64.1 | plane plate |
| 14 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number and the half field are those of the aberration plots, given in the text. The focal
  length is not printed; the table gives 0.577 mm.
- The image lies on the back of the last glass plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
