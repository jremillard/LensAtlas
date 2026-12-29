# Catadioptric objective for wafer inspection, NA 0.98, 2 mm field

- lens: US7136159B2/table-7
- source: US7136159B2
- example: TABLE-US-00007, FIG. 33, in text.md
- type: microscope objective, mirrors
- elements: 14
- surfaces: sphere, mirror
- materials: fused silica
- configurations: 1
- object: infinity
- focal_length_mm: 7.653
- numerical_aperture: 0.98
- object_field_mm: 2.0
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
- Entrance pupil diameter: 2 × focal length × numerical aperture = 14.9999.
- Field: image heights up to 1.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | external pupil |
| 2 | sphere | infinity | 56.10343 | air |  |
| 3 | sphere | 172.92817 | 6.5 | 1.499776 |  |
| 4 | sphere | -51.1564 | 1 | air |  |
| 5 | sphere | 36.69504 | 7 | 1.499776 |  |
| 6 | sphere | -101.81708 | 9.33307 | air |  |
| 7 | sphere | -40.11542 | 3 | 1.499776 |  |
| 8 | sphere | -131.54232 | 32.30953 | air |  |
| 9 | sphere | -10.542 | 5.29845 | 1.499776 |  |
| 10 | sphere | -13.00226 | 126.3807 | air |  |
| 11 | sphere | -1615.27308 | 4.5 | 1.499776 |  |
| 12 | sphere | 60.17164 | 7.97588 | air |  |
| 13 | sphere | -26045 | 7.5 | 1.499776 |  |
| 14 | sphere | -107.86582 | 0.1 | air |  |
| 15 | sphere | 407.32327 | 8 | 1.499776 |  |
| 16 | sphere | -158.71706 | 0.1 | air |  |
| 17 | sphere | 41.13105 | 22.90344 | 1.499776 |  |
| 18 | sphere | 476.7402 | 8.02351 | air |  |
| 19 | sphere | -108.54992 | 17.81428 | 1.499776 |  |
| 20 | sphere | 52.28708 | 32.71346 | air |  |
| 21 | sphere | 744.72666 | 17 | 1.499776 |  |
| 22 | sphere | -47.71508 | 21.2116 | air |  |
| 23 | sphere | 112.01284 | 7 | 1.499776 |  |
| 24 | sphere | -132.26649 | 0.1 | air |  |
| 25 | sphere | 46.50995 | 6 | 1.499776 |  |
| 26 | sphere | 213.25215 | 13 | air |  |
| 27 | sphere | infinity | 51.58643 | air | hole in the concave mirror, picture in between |
| 28 | sphere | infinity | 26.79611 | 1.499776 |  |
| 29 | sphere | infinity | -26.79611 | mirror | mirror coating on the back of the plate |
| 30 | sphere | infinity | -51.58643 | air |  |
| 31 | sphere | 88.23207 | 51.58643 | mirror | concave mirror |
| 32 | sphere | infinity | 26.79611 | 1.499776 |  |
| 33 | sphere | infinity | 0.75 | air |  |
| 34 | sphere | infinity |  |  | image |

The number in the material column is the index of fused silica at 266 nm, as printed in the text.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.653 | mm | 0.0306 | printed | text |
| bf | working distance, last surface to the paraxial image |  | 0.75 | mm | 0.004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the detector side to the wafer, as the table is printed.
- Field: half of the field diameter in the text, on the wafer.
- The table was read by an AI from the text of the patent and traced before it was taken.
