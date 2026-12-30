# Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 120 degrees

- lens: US5446581A/table-iii
- source: US5446581A
- example: Table III, in text.md
- type: infrared camera
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 60.0
- wavelength_um: 4.0
- reading: AI

## Description

A wide-angle lens for heat radiation, by Lockheed. Its stop lies behind the last lens, so that the
stop and the detector can be cooled together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 4 µm.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: 6.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -513.31095 | 2.5 | 4.024610 | germanium |
| 2 | 107.1153 | 45 | air |  |
| 3 | 49.13908 | 2.5 | 4.024610 | germanium |
| 4 | 36.94364 | 5 | air |  |
| 5 | 252.05523 | 4.5 | 3.425406 | silicon |
| 6 | -141.8703 | 50 | air |  |
| 7 | -117.37876 | 3.5 | 3.425406 | silicon |
| 8 | -68.33107 | 1 | air |  |
| 9 | 19.50573 | 3.5 | 3.425406 | silicon |
| 10 | 24.59003 | 5 | air |  |
| 11 | infinity | 10.699595 | air | aperture stop |

Materials are the printed index at 4 µm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | text: designed for a focal length of 6 mm |
| bf | distance from the stop to the image |  | 10.699595 | mm | 0.1 | printed | Table III |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 120 degrees; half of it is used here.
- The text gives the relative aperture F/1.
- The table was read by an AI from the text of the patent and traced before it was taken.
