# Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 120 degrees

- lens: US5446581A/table-i
- source: US5446581A
- example: Table I, in text.md
- type: infrared camera
- elements: 4
- surfaces: sphere, conic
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: 6.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.99509 | 2.5 | 3.425406 | silicon |
| 2 | 34.37579 | 60 | air |  |
| 3 | -59.88651 | 3 | 3.425406 | silicon, asphere |
| 4 | -58.88825 | 30 | air |  |
| 5 | -76.93851 | 3.5 | 3.425406 | silicon |
| 6 | -52.16937 | 7 | air |  |
| 7 | 25.90995 | 3.5 | 3.425406 | silicon |
| 8 | 37.17134 | 5 | air |  |
| 9 | infinity | 14.46574 | air | aperture stop |

Materials are the printed index at 4 µm.

| surface | K |
|---|---|
| 3 | 6.313089 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | text: designed for a focal length of 6 mm |
| bf | distance from the stop to the image |  | 14.46574 | mm | 0.1 | printed | Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 120 degrees; half of it is used here.
- The text gives the relative aperture F/1.
- The table was read by an AI from the text of the patent and traced before it was taken.
