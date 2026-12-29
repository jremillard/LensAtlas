# Catadioptric objective for wafer inspection, NA 0.97, 1 mm field

- lens: US7136159B2/table-2
- source: US7136159B2
- example: TABLE-US-00002, FIG. 17, in text.md
- type: microscope objective, mirrors
- elements: 10
- surfaces: sphere, mirror
- materials: fused silica
- configurations: 1
- object: infinity
- focal_length_mm: 15.46
- numerical_aperture: 0.97
- object_field_mm: 1.0
- wavelength_um: 0.266
- reading: AI

## Description

An objective for looking for defects on semiconductor wafers with deep ultraviolet laser light of
266 nm, by KLA-Tencor, from the patent "Excimer laser inspection system". A group of lenses makes a
small picture in the hole of a concave mirror. The light then passes a glass plate, is reflected by
its back, by the concave mirror, and goes through the plate again to the wafer. Everything is fused
silica. It has a Strehl ratio of 0.98 (text).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 266 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 29.9924.
- Field: image heights up to 0.5.
- Image: surface 26, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -33.497056 | 5.689687 | 1.499776 |  |
| 2 | sphere | -32.189281 | 0.1 | air |  |
| 3 | sphere | 196.880765 | 4 | 1.499776 |  |
| 4 | sphere | 25.684572 | 6.56021 | air |  |
| 5 | sphere | 357.899464 | 5 | 1.499776 |  |
| 6 | sphere | -90.078811 | 0.1 | air |  |
| 7 | sphere | 24.037819 | 12.75 | 1.499776 |  |
| 8 | sphere | 432.836029 | 5.920196 | air |  |
| 9 | sphere | -40.013173 | 3.25 | 1.499776 |  |
| 10 | sphere | infinity | 0 | air |  |
| 11 | sphere | infinity | 0 | air | stop |
| 12 | sphere | infinity | 10.62412 | air |  |
| 13 | sphere | 26.394355 | 20 | 1.499776 |  |
| 14 | sphere | 19.724315 | 4.038458 | air |  |
| 15 | sphere | 128.412673 | 9.508548 | 1.499776 |  |
| 16 | sphere | -24.741473 | 0.1 | air |  |
| 17 | sphere | 21.128369 | 4 | 1.499776 |  |
| 18 | sphere | -155.179382 | 10.5 | air |  |
| 19 | sphere | infinity | 47.457785 | air | hole in the concave mirror, picture in between |
| 20 | sphere | infinity | 14.508002 | 1.499776 |  |
| 21 | sphere | infinity | -14.508002 | mirror | mirror coating on the back of the plate |
| 22 | sphere | infinity | -47.457785 | air |  |
| 23 | sphere | 75.786086 | 47.457785 | mirror | concave mirror |
| 24 | sphere | infinity | 14.508002 | 1.499776 |  |
| 25 | sphere | infinity | 0.5 | air |  |
| 26 | sphere | infinity |  |  | image |

The number in the material column is the index of fused silica at 266 nm, as printed in the text.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.46 | mm | 0.0618 | printed | text |
| bf | working distance, last surface to the paraxial image |  | 0.5 | mm | 0.004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the detector side to the wafer, as the table is printed.
- Field: half of the field diameter in the text, on the wafer.
- The table was read by an AI from the text of the patent and traced before it was taken.
