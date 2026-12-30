# Tube lens for wafer inspection at 266 nm, 153 mm, weakest position of a zoom

- lens: US7136159B2/table-9
- source: US7136159B2
- example: TABLE-US-00009, FIG. 37, in text.md
- type: microscope tube lens
- elements: 6
- surfaces: sphere
- materials: fused silica
- configurations: 1
- object: infinity
- focal_length_mm: 153
- numerical_aperture: 0.049
- wavelength_um: 0.266
- reading: AI

## Description

A lens that makes the picture on the detector of a machine for looking for defects on semiconductor
wafers with laser light of 266 nm, by KLA-Tencor, from the patent "Excimer laser inspection system".
The light from the objective arrives parallel. It is a zoom for magnifications of 20 to 200, moved
by its four rear lenses. The patent prints only the position for 20.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 266 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: 152.9098 in front of surface 1.
- Entrance pupil diameter 15.
- Field: image heights up to 19.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1002.31432 | 7 | 1.49968 |  |
| 2 | -140.48005 | 192.59159 | air |  |
| 3 | 127.96246 | 10 | 1.49968 |  |
| 4 | 1694.87685 | 423.59936 | air |  |
| 5 | 58.02517 | 8 | 1.49968 |  |
| 6 | -126.9934 | 1.00992 | air |  |
| 7 | 34.98956 | 17.94389 | 1.49968 |  |
| 8 | 136.51285 | 2.2823 | air |  |
| 9 | -132.38435 | 3.12463 | 1.49968 |  |
| 10 | 20.90456 | 5.07104 | air |  |
| 11 | -25.78032 | 10.53393 | 1.49968 |  |
| 12 | -27.58716 | 148.87138 | air |  |

The number in the material column is the index of fused silica at 266 nm, as printed in the text.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 153 | mm | 0.612 | printed | text |
| bf | back focal length |  | 148.87138 | mm | 0.595 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: half of the 38 mm detector named in the text.
- The space behind surface 4 changes with the magnification. The text says that the four rear lenses
  move by 160 mm and the detector by 777 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- There is a picture of the object inside the lens, so the traced focal length is negative, -153.2
  mm. The patent prints its size.
