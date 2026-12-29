# Catadioptric objective for wafer inspection, NA 0.98, 1 mm field

- lens: US7136159B2/table-3
- source: US7136159B2
- example: TABLE-US-00003, FIG. 29, in text.md
- type: microscope objective, mirrors
- elements: 10
- surfaces: sphere, mirror
- materials: fused silica
- configurations: 1
- object: infinity
- focal_length_mm: 15.31
- numerical_aperture: 0.98
- object_field_mm: 1.0
- wavelength_um: 0.266
- reading: AI

## Description

An objective for looking for defects on semiconductor wafers with deep ultraviolet laser light of
266 nm, by KLA-Tencor, from the patent "Excimer laser inspection system". A group of lenses makes a
small picture in the hole of a concave mirror. The light then passes a glass plate, is reflected by
its back, by the concave mirror, and goes through the plate again to the wafer. Everything is fused
silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 266 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 30.0076.
- Field: image heights up to 0.5.
- Image: surface 26, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -34.690724 | 5 | 1.499776 |  |
| 2 | sphere | -32.508483 | 0.1 | air |  |
| 3 | sphere | 251.168193 | 4 | 1.499776 |  |
| 4 | sphere | 25.262657 | 6.670812 | air |  |
| 5 | sphere | 512.120638 | 5 | 1.499776 |  |
| 6 | sphere | -85.950636 | 0.1 | air |  |
| 7 | sphere | 24.03021 | 13.002285 | 1.499776 |  |
| 8 | sphere | 386.838892 | 6.258149 | air |  |
| 9 | sphere | -38.824067 | 3.25 | 1.499776 |  |
| 10 | sphere | infinity | 0 | air |  |
| 11 | sphere | infinity | 0 | air | stop |
| 12 | sphere | infinity | 13.615825 | air |  |
| 13 | sphere | 28.596934 | 20 | 1.499776 |  |
| 14 | sphere | 20.398707 | 3.564297 | air |  |
| 15 | sphere | 53.168289 | 8.560685 | 1.499776 |  |
| 16 | sphere | -25.471785 | 0.1 | air |  |
| 17 | sphere | 24.150867 | 4 | 1.499776 |  |
| 18 | sphere | -265.293182 | 10.5 | air |  |
| 19 | sphere | infinity | 47.439408 | air | hole in the concave mirror, picture in between |
| 20 | sphere | infinity | 14.890298 | 1.499776 |  |
| 21 | sphere | infinity | -14.890298 | mirror | mirror coating on the back of the plate |
| 22 | sphere | infinity | -47.439408 | air |  |
| 23 | sphere | 75.80846 | 47.439408 | mirror | concave mirror |
| 24 | sphere | infinity | 14.890298 | 1.499776 |  |
| 25 | sphere | infinity | 0.5 | air |  |
| 26 | sphere | infinity |  |  | image |

The number in the material column is the index of fused silica at 266 nm, as printed in the text.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.31 | mm | 0.0612 | printed | text |
| bf | working distance, last surface to the paraxial image |  | 0.5 | mm | 0.004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the detector side to the wafer, as the table is printed.
- Misprint: the patent prints 3.564297 for the thickness of surface 17, the same number as for
  surface 14, and 10.00000 for surface 18. The other designs of the family (Tables 2 and 4 of the
  text) have 4.000000 and 10.50000 there. With these the focal length is 15.31 mm, the wafer is in
  focus at 0.5 mm and the path difference on the axis is 0.13 wavelengths, as good as in the other
  two. With the printed numbers it is 590 wavelengths. So 4 and 10.5 are used.
- Field: half of the field diameter in the text, on the wafer.
- The table was read by an AI from the text of the patent and traced before it was taken.
