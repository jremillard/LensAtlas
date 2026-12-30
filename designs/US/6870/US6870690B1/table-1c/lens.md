# Camera lens that sits inside an infrared lens, 26.6 mm

- lens: US6870690B1/table-1c
- source: US6870690B1
- example: Table 1C, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.6
- wavelength_um: 0.5876
- reading: AI

## Description

The half for visible light of a lens for two kinds of light. It sits in a hole in the middle of
large infrared lenses. A prism behind it turns the light to the side, to its own camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: not given. Use 8. No expected value depends on it.
- Field: image heights up to 5.8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.79642 | 1.36 | 1.62004/36.37 | F2 |
| 2 | 388.6092 | 8.5 | air |  |
| 3 | -17.34062 | 0.68 | 1.48749/70.41 | FK5, stop |
| 4 | 16.56215 | 6.084034 | air |  |
| 5 | -933.3208 | 3.4 | 1.58913/61.27 | SK5 |
| 6 | -8.625559 | 3.4 | 1.78472/25.76 | SF11 |
| 7 | -17.53535 | 0.1 | air |  |
| 8 | 47.34954 | 3 | 1.5168/64.17 | BK7 |
| 9 | -22.6334 | 1 | air |  |
| 10 | infinity | 12.7 | 1.5168/64.17 | BK7 prism, light path straight |
| 11 | infinity | 23.55 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image behind the last surface |  | 23.55 | mm | 0.05 | printed | Table 1C, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length was calculated: 26.57 mm. The light on the axis comes together within 0.06
  wavelengths for a beam of 8 mm.
- Left out: the near settings of Table 1D. They change the space behind surface 2 from 8.5 to 10 mm
  and more, and then the picture does not stay sharp in the table as printed.
- The mirror face of the prism is left out, the path is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
