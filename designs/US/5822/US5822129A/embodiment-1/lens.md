# Projection lens, 6 elements, 22.921 mm, f/3.71

- lens: US5822129A/embodiment-1
- source: US5822129A
- example: Embodiment 1 (Table 1) in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.921
- f_number: 3.71
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Nikon Corporation from the patent "Projection lens system". It has 6 elements
and 4 aspheric surfaces. The focal length is 22.921 mm at f/3.71, with a half field of 38.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 847 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.6983 | 7 | 1.49108 / 57.57 | element 1, asphere |
| 2 | 98 | 3 | air | asphere |
| 3 | 414.28 | 2 | 1.5168 / 64.2 | element 2 |
| 4 | 23.74 | 65 | air |  |
| 5 | -32.9281 | 5 | 1.49108 / 57.57 | element 3, asphere |
| 6 | -30 | 6 | air | asphere |
| 7 | 509.69 | 17 | 1.61272 / 58.58 | element 4 |
| 8 | -33 | 10 | air |  |
| 9 | 64.847 | 1.5 | 1.84666 / 23.78 | element 5 |
| 10 | 24.2 | 14.5 | 1.61272 / 58.58 | element 6 |
| 11 | 380 | 41.3018 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.8151E-06 | -9.3664E-10 | 4.4765E-14 |
| 2 | 0 | -2.7993E-06 | -9.4303E-10 | 9.0258E-13 |
| 5 | 0 | -3.9629E-06 | -4.6134E-08 | 2.3064E-10 |
| 6 | 0 | 7.5819E-06 | -1.077E-08 | 1.594E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| img | paraxial image from the last surface | object at 847 | 41.3018 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the diaphragm between surfaces 4 and 5 and prints no distance. It is put at
  surface 5 here: the text wants the lens nearly telecentric toward the picture, and the rays over
  the whole field pass and meet best (within 0.25 mm at the edge) with the stop there. In the middle
  of the space a third of them would not get through.
- The patent prints 1 + K as its conic number. The K of this table is that number minus 1.
- The patent prints r5 = 32.9281. This is a misprint for -32.9281: with the minus sign the image
  distance (41.30), the ratios f1/f2 and f22/f2 of the patent and the sign of this surface in the
  other embodiments all agree.
- The patent prints f = 22.82. The table gives 22.92, and the other embodiments print 22.93. So
  22.82 is probably a misprint.
- The table was read by an AI from the text of the patent and traced before it was taken.
