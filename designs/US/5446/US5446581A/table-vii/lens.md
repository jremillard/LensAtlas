# Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 170 degrees

- lens: US5446581A/table-vii
- source: US5446581A
- example: Table VII, in text.md
- type: infrared camera
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 85.0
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
- Stop: surface 10.
- Entrance pupil diameter: 6.
- Half field: 85.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.24468 | 2.5 | 3.425406 | silicon |
| 2 | 36.29113 | 56 | air |  |
| 3 | -76.15656 | 3 | 3.425406 | silicon, asphere |
| 4 | -65.17392 | 33 | air |  |
| 5 | -71.96637 | 3.5 | 3.425406 | silicon |
| 6 | -53.16908 | 9 | air |  |
| 7 | 33.25649 | 3.5 | 3.425406 | silicon |
| 8 | 51.89328 | 5 | air |  |
| 9 | infinity | 2 | 1.675244 | sapphire |
| 10 | infinity | 17.109679 | air | aperture stop |

Materials are the printed index at 4 µm.

| surface | K |
|---|---|
| 3 | 7.924001 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | text: designed for a focal length of 6 mm |
| bf | distance from the stop to the image |  | 17.109679 | mm | 0.1 | printed | Table VII |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 170 degrees; half of it is used here.
- The text gives the relative aperture F/1.
- The table was read by an AI from the text of the patent and traced before it was taken.
