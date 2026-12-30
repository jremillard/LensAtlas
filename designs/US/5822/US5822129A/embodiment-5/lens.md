# Projection lens, 8 elements, 22.93 mm, f/3.62

- lens: US5822129A/embodiment-5
- source: US5822129A
- example: Embodiment 5 (Table 5) in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.93
- f_number: 3.62
- half_field_deg: 36.15
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Nikon Corporation from the patent "Projection lens system". It has 8 elements
and 4 aspheric surfaces. The focal length is 22.93 mm at f/3.62, with a half field of 36.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 230.5 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.6983 | 7 | 1.49084 / 57.07 | element 1, asphere |
| 2 | 98 | 5 | air | asphere |
| 3 | 179.0926 | 2 | 1.516799 / 64.2 | element 2 |
| 4 | 21.0544 | 58 | air |  |
| 5 | -32.9281 | 5 | 1.49084 / 57.07 | element 3, asphere |
| 6 | -30 | 6 | air | asphere |
| 7 | -413.4146 | 15 | 1.612716 / 58.58 | element 4 |
| 8 | -30.4879 | 5 | air |  |
| 9 | 86.3419 | 2 | 1.755204 / 27.53 | element 5 |
| 10 | 33 | 7 | 1.612716 / 58.58 | element 6 |
| 11 | 51.6689 | 5 | air |  |
| 12 | 56.5014 | 15 | 1.612716 / 58.58 | element 7 |
| 13 | -37 | 2 | 1.755204 / 27.53 | element 8 |
| 14 | -155.2089 | 6 | air |  |
| 15 | infinity | 40 | 1.620046 / 36.3 |  |
| 16 | infinity | 9.3004 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 8.5534E-06 | -4.2123E-09 | 3.1603E-12 |
| 2 | 0 | 6.5891E-06 | -7.3674E-09 | 2.4265E-12 |
| 5 | 0 | -1.0243E-05 | -2.8012E-08 | 1.1311E-10 |
| 6 | 0 | 4.1735E-06 | 3.7607E-09 | 1.1348E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.93 | mm | 0.0917 | printed | Embodiment 5 (Table 5) in text.md |
| img | paraxial image from the last surface | object at 230.5 | 9.3004 | mm | 0.05 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm between surfaces 4 and 5 and prints no distance. It is put at
  surface 5 here: the text wants the lens nearly telecentric toward the picture, and rays over the
  whole field meet best (within 0.07 mm at the edge) with the stop there.
- The patent prints 1 + K as its conic number. The K of this table is that number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
