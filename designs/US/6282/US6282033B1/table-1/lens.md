# Digital camera lens with the stop in front, 4 elements, 4.5 mm, f/2.8

- lens: US6282033B1/table-1
- source: US6282033B1
- example: Table I, FIG. 1
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A small lens for digital still cameras. The stop lies in front of all lenses, so a thin camera has
room for a shutter there. From the patent "Lens with external aperture stop".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.019358679 | air | stop |
| 2 | 3.86306 | 0.97497407 | 1.85544 / 36.59 |  |
| 3 | -10.949689 | 0.41938736 | air |  |
| 4 | -3.5840039 | 0.70701838 | 1.91761 / 21.51 |  |
| 5 | 5.5340363 | 0.33068768 | air |  |
| 6 | -6.046165 | 1.2803852 | 1.80279 / 46.76 |  |
| 7 | -2.859105 | 0 | air |  |
| 8 | 6.2365452 | 1.3698834 | 1.713 / 53.83 |  |
| 9 | -26.474757 | 2.9640898 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.05 | printed | claim 4 in text.md, "about 4.5 mm" |
| length | distance from the stop to the image |  | 8.05 | mm | 0.05 | printed | text before Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field and F-number are from the text: "a field of view of +/-30 degrees at a relative aperture as
  large as f/2.8".
- The image is drawn at the printed last distance. The paraxial image is 0.04 mm behind it.
- The table was read by an AI from the text of the patent and traced before it was taken.
