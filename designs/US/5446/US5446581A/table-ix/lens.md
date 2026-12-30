# Wide-angle infrared lens with a cold stop, f = 6 mm, F/0.7, field 120 degrees

- lens: US5446581A/table-ix
- source: US5446581A
- example: Table IX, in text.md
- type: infrared camera
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 60.0
- wavelength_um: 10.0
- reading: AI

## Description

A wide-angle lens for heat radiation, by Lockheed. Its stop lies behind the last lens, so that the
stop and the detector can be cooled together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 µm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: 8.6.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.41336 | 2.5 | 4.003073 | germanium |
| 2 | 32.07998 | 60 | air |  |
| 3 | -82.42941 | 3 | 4.003073 | germanium, asphere |
| 4 | -74.76767 | 34 | air |  |
| 5 | -64.26079 | 5 | 4.003073 | germanium |
| 6 | -53.56433 | 1 | air |  |
| 7 | 38.22219 | 5 | 4.003073 | germanium |
| 8 | 53.00037 | 8 | air |  |
| 9 | infinity | 17.435026 | air | aperture stop |

Materials are the printed index at 10 µm.

| surface | K |
|---|---|
| 3 | 9.118296 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | text: designed for a focal length of 6 mm |
| bf | distance from the stop to the image |  | 17.435026 | mm | 0.1 | printed | Table IX |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 120 degrees; half of it is used here.
- The text gives the relative aperture F/0.7.
- The table was read by an AI from the text of the patent and traced before it was taken.
