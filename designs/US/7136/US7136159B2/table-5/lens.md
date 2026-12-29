# Catadioptric objective for wafer inspection, NA 0.97, 4 mm field

- lens: US7136159B2/table-5
- source: US7136159B2
- example: TABLE-US-00005, FIG. 31, in text.md
- type: microscope objective, mirrors
- elements: 10
- surfaces: sphere, mirror
- materials: fused silica
- configurations: 1
- object: infinity
- focal_length_mm: 17.53
- numerical_aperture: 0.97
- object_field_mm: 4.0
- wavelength_um: 0.266
- reading: AI

## Description

An objective for looking for defects on semiconductor wafers with deep ultraviolet laser light of
266 nm, by KLA-Tencor, from the patent "Excimer laser inspection system". A group of lenses makes a
small picture in the hole of a concave mirror. The light then passes a glass plate, is reflected by
its back, by the concave mirror, and goes through the plate again to the wafer. Everything is fused
silica. The field of 4 mm is large for such a high aperture. The patent gives Strehl ratios of 0.50
to 0.73 over it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 266 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 34.0082.
- Field: image heights up to 2.
- Image: surface 26, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -49.313195 | 7 | 1.499776 |  |
| 2 | sphere | -48.825209 | 0.1 | air |  |
| 3 | sphere | 75.954248 | 5.5 | 1.499776 |  |
| 4 | sphere | 34.364908 | 5.563965 | air |  |
| 5 | sphere | 80.813499 | 17.86713 | 1.499776 |  |
| 6 | sphere | 39.762098 | 10.928315 | air |  |
| 7 | sphere | 102.036933 | 8 | 1.499776 |  |
| 8 | sphere | -255.018249 | 0.1 | air |  |
| 9 | sphere | 29.518372 | 21.076921 | 1.499776 |  |
| 10 | sphere | 2837.5 | 1.775488 | air |  |
| 11 | sphere | infinity | 0 | air |  |
| 12 | sphere | infinity | 6.140712 | air | stop, Fourier plane |
| 13 | sphere | -43.892944 | 39.00022 | 1.499776 |  |
| 14 | sphere | -48.033761 | 8.316604 | air |  |
| 15 | sphere | 106.289831 | 6 | 1.499776 |  |
| 16 | sphere | -68.034207 | 0.1 | air |  |
| 17 | sphere | 34.18163 | 4.5 | 1.499776 |  |
| 18 | sphere | -10338 | 12 | air |  |
| 19 | sphere | infinity | 55.056163 | air | hole in the concave mirror, picture in between |
| 20 | sphere | 5404.7 | 19.061584 | 1.499776 |  |
| 21 | sphere | infinity | -19.061584 | mirror | mirror coating on the back of the plate |
| 22 | sphere | 5404.7 | -55.056163 | air |  |
| 23 | sphere | 89.730011 | 55.056163 | mirror | concave mirror |
| 24 | sphere | 5404.7 | 19.061584 | 1.499776 |  |
| 25 | sphere | infinity | 0.5 | air |  |
| 26 | sphere | infinity |  |  | image |

The number in the material column is the index of fused silica at 266 nm, as printed in the text.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.53 | mm | 0.0701 | printed | text |
| bf | working distance, last surface to the paraxial image |  | 0.5 | mm | 0.004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is traced from the detector side to the wafer, as the table is printed.
- Field: half of the field diameter in the text, on the wafer.
- The table was read by an AI from the text of the patent and traced before it was taken.
