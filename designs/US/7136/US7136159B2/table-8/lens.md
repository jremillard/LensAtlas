# Tube lens for wafer inspection at 266 nm, 555.6 mm

- lens: US7136159B2/table-8
- source: US7136159B2
- example: TABLE-US-00008, FIGS. 35 and 36, in text.md
- type: microscope tube lens
- elements: 2
- surfaces: sphere
- materials: fused silica
- configurations: 1
- object: infinity
- focal_length_mm: 555.6
- numerical_aperture: 0.027
- wavelength_um: 0.266
- reading: AI

## Description

A lens that makes the picture on the detector of a machine for looking for defects on semiconductor
wafers with laser light of 266 nm, by KLA-Tencor, from the patent "Excimer laser inspection system".
The light from the objective arrives parallel. It magnifies a field of 1 mm to 36 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 266 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: 46.09049 in front of surface 1.
- Entrance pupil diameter 30.
- Field: image heights up to 18.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -49.9806 | 10 | 1.499776 |  |
| 2 | -56.665981 | 1 | air |  |
| 3 | -217.218335 | 6 | 1.499776 |  |
| 4 | -111.297311 | 599.512125 | air |  |

The number in the material column is the index of fused silica at 266 nm, as printed in the text.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 555.6 | mm | 2.22 | printed | text |
| bf | back focal length |  | 599.512125 | mm | 2.4 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the picture is 36 mm long, as the text says.
- The table was read by an AI from the text of the patent and traced before it was taken.
