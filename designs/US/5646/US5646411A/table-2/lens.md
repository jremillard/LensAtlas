# Laser scanning objective for DNA chips, 7 elements, NA 0.25

- lens: US5646411A/table-2
- source: US5646411A
- example: Table 2, in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere
- materials: catalog glass
- configurations: 1
- object: infinity
- numerical_aperture: 0.25
- wavelength_um: 0.5145
- reading: AI

## Description

An objective for a laser scanner that reads the glowing dots of DNA chips, by Molecular Dynamics. It
scans a field of 1 cm with a spot of 10 um. The light goes in as a thin laser beam from the scanning
mirror and the glow comes back through the whole lens. Color along the axis is left uncorrected in
favor of color across the field.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 27.67 in front of surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12.69.
- Field: image heights up to 5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.95 | 3.89 | SK14 |  |
| 2 | 224.24 | 0.2 | air |  |
| 3 | 19.85 | 5.21 | SK14 |  |
| 4 | 136.67 | 0.65 | air |  |
| 5 | 134.23 | 2.1 | SF11 |  |
| 6 | 24.8 | 3.84 | air |  |
| 7 | -28.59 | 6.44 | SF5 |  |
| 8 | -60.2 | 4.86 | air |  |
| 9 | 27.86 | 5.73 | SK14 |  |
| 10 | -36.27 | 0.24 | air |  |
| 11 | 11.4 | 5.02 | SK14 |  |
| 12 | 88.81 | 0.69 | air |  |
| 13 | -33.76 | 1.32 | SF11 |  |
| 14 | 11.9 | 3.69 | air |  |

At 514.5 nm: SK14 1.60768, SF11 1.7988, SF5 1.68234.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | working distance: image from the last surface |  | 3.69 | mm | 0.05 | printed | Table 2, in text.md: last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the focal length. It is 25.38 mm, calculated.
- Aperture and field are those of Table 1, column "Macro Objective": NA 0.25, scanned field 1 cm
  (diagonal). The micro objective of Table 1 (NA 0.75) has no lens data.
- The table was read by an AI from the text of the patent and traced before it was taken.
