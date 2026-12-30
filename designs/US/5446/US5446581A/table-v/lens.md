# Wide-angle infrared lens with a cold stop, f = 6 mm, F/1, field 120 degrees

- lens: US5446581A/table-v
- source: US5446581A
- example: Table V, in text.md
- type: infrared camera
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 60.0
- wavelength_um: 4.6
- reading: AI

## Description

A wide-angle lens for heat radiation, by Lockheed. Its stop lies behind the last lens, so that the
stop and the detector can be cooled together.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 4.6 µm.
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
| 1 | 27.69562 | 2.5 | 4.018351 | germanium |
| 2 | 16.06076 | 35 | air | asphere |
| 3 | -292.29014 | 3 | 4.018351 | germanium |
| 4 | -89.53092 | 10 | air | asphere |
| 5 | 238.76154 | 4 | 3.423273 | silicon |
| 6 | -62.6108 | 2 | air |  |
| 7 | infinity | 2.5 | 3.423273 | silicon |
| 8 | infinity | 1 | air |  |
| 9 | infinity | 15.162707 | air | aperture stop |

Materials are the printed index at 4.6 µm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.256502 | 0 | 0 | 0 | 0 |
| 4 | 3.477239 | 8.47012E-06 | 1.01446E-08 | 2.68179E-12 | 5.87402E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | text: designed for a focal length of 6 mm |
| bf | distance from the stop to the image |  | 15.162707 | mm | 0.1 | printed | Table V |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the full field of 120 degrees; half of it is used here.
- The text gives the relative aperture F/1.
- The patent prints the conic constant 3.477239 and the terms A to D under surface 3, and the text
  says so too. There the rays of the full aperture miss the focus by 7 mm. On surface 4 they fit, so
  they are used there.
- D is printed as .158740E-12 in Table V and as .1587402E-12 in the claims, one digit longer than
  the other terms. With .587402E-13, which is the claim without its first digit, the spots shrink to
  about 14 to 24 µm (root mean square of a fan) over the whole field, near the 9.6 to 16.6 µm
  printed. With the printed number they are 23 to 72 µm. This number is used here. When all terms
  were left free in turn, the best D was 0.369 times the printed one; this one is 0.370 times.
- The table was read by an AI from the text of the patent and traced before it was taken.
