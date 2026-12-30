# Camera lens, 5 elements, 5.36 mm, f/2.84

- lens: US5703726A/example-5
- source: US5703726A
- example: Example 5 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.36
- f_number: 2.84
- half_field_deg: 29.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Reverse telephoto lens". It has 5 elements
and 1 aspheric surface. The focal length is 5.36 mm at f/2.84, with a half field of 29.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -100 | 5 | 1.691 / 54.7 | element 1 |
| 2 | 8.17 | 3.99 | air |  |
| 3 | -15.71 | 4 | 1.62004 / 36.4 | element 2 |
| 4 | -9.41 | 15 | air |  |
| 5 | infinity | 1.59 | air | stop |
| 6 | 7.03 | 3 | 1.728 / 50.6 | element 3 |
| 7 | -10.6549604168 | 1 | air | asphere |
| 8 | -6.15 | 1.89 | 1.78206 / 26 | element 4 |
| 9 | 6.15 | 0.84 | air |  |
| 10 | 27.13 | 2.35 | 1.7998 / 46.2 | element 5 |
| 11 | -6.25 | 3.28 | air |  |
| 12 | infinity | 3.02 | 1.5443 / 70.2 | blur filter |
| 13 | infinity | 1.5 | air |  |
| 14 | infinity | 0.76 | 1.53338 / 61.3 | cover glass |
| 15 | infinity | 0.87 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | -1.692032 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.36 | mm | 0.0214 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.87 | mm | 0.03 | printed | Example 5 in text.md |
| bf_glassfree | paraxial focus from surface 11 without the plates behind it | surfaces 1 to 11 only | 8.105 | mm | 0.03 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The values c7 and k7 of the table are the curvature and the conic constant of surface 7; the
  radius here is 1 / c7.
- Surfaces 12 to 15 are the blur filter and the cover glass of the sensor.
- The printed back focal length of 8.105 mm counts from surface 11, without the filter and the cover
  glass; it follows from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
