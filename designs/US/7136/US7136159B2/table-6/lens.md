# Catadioptric objective for wafer inspection, NA 0.97, 1 mm field

- lens: US7136159B2/table-6
- source: US7136159B2
- example: TABLE-US-00006, FIG. 32, in text.md
- type: microscope objective, mirrors
- elements: 12
- surfaces: sphere, mirror
- materials: fused silica
- configurations: 1
- object: infinity
- focal_length_mm: 7.732
- numerical_aperture: 0.97
- object_field_mm: 1.0
- wavelength_um: 0.266
- reading: AI

## Description

An objective for looking for defects on semiconductor wafers with deep ultraviolet laser light of
266 nm, by KLA-Tencor, from the patent "Excimer laser inspection system". A group of lenses makes a
small picture in the hole of a concave mirror. The light then passes a glass plate, is reflected by
its back, by the concave mirror, and goes through the plate again to the wafer. Everything is fused
silica. Extra lenses in front put a picture of the aperture outside the lens, where filters can be
placed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 266 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.0001.
- Field: image heights up to 0.5.
- Image: surface 30, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | external pupil |
| 2 | sphere | infinity | 62.515852 | air |  |
| 3 | sphere | 73.034166 | 5 | 1.499776 |  |
| 4 | sphere | -93.30591 | 91.324812 | air |  |
| 5 | sphere | 21.680281 | 4 | 1.499776 |  |
| 6 | sphere | 51.554023 | 43.401528 | air |  |
| 7 | sphere | -10.644592 | 20 | 1.499776 |  |
| 8 | sphere | -19.624195 | 77.871853 | air |  |
| 9 | sphere | 225.891254 | 4 | 1.499776 |  |
| 10 | sphere | 28.200709 | 5.753232 | air |  |
| 11 | sphere | 383.158596 | 6 | 1.499776 |  |
| 12 | sphere | -82.143752 | 0.1 | air |  |
| 13 | sphere | 26.7469644 | 14 | 1.499776 |  |
| 14 | sphere | -185.222466 | 5.859221 | air |  |
| 15 | sphere | -36.66498 | 4 | 1.499776 |  |
| 16 | sphere | -135.155561 | 20.360279 | air |  |
| 17 | sphere | 28.058433 | 20 | 1.499776 |  |
| 18 | sphere | 17.43383 | 4.434055 | air |  |
| 19 | sphere | 34.161468 | 7.5 | 1.499776 |  |
| 20 | sphere | -24.210328 | 0.1 | air |  |
| 21 | sphere | 22.396238 | 3.5 | 1.499776 |  |
| 22 | sphere | 81.185257 | 11.5 | air |  |
| 23 | sphere | infinity | 48.014929 | air | hole in the concave mirror, picture in between |
| 24 | sphere | infinity | 15.264241 | 1.499776 |  |
| 25 | sphere | infinity | -15.264241 | mirror | mirror coating on the back of the plate |
| 26 | sphere | infinity | -48.014929 | air |  |
| 27 | sphere | 77.029248 | 48.014929 | mirror | concave mirror |
| 28 | sphere | infinity | 15.264241 | 1.499776 |  |
| 29 | sphere | infinity | 0.5 | air |  |
| 30 | sphere | infinity |  |  | image |

The number in the material column is the index of fused silica at 266 nm, as printed in the text.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | working distance, last surface to the paraxial image |  | 0.5 | mm | 0.004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the detector side to the wafer, as the table is printed.
- Misprint: the patent prints -5.264241 for the thickness of surface 25, the way back through the
  plate. It is -15.264241, the same as the way in.
- Focal length: the text says 12.37 mm. The table gives 7.732 mm, and with it the aperture 0.97
  needs a beam of 15.0 mm, which is the printed size of the pupil (7.5 mm radius). So the focal
  length of the text is not compared.
- Field: half of the field diameter in the text, on the wafer.
- The table was read by an AI from the text of the patent and traced before it was taken.
