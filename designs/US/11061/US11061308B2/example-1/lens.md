# Projection zoom lens, 12 elements, 5.18 mm, f/2

- lens: US11061308B2/example-1
- source: US11061308B2
- example: Example 1, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.18
- f_number: 2
- half_field_deg: 67.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection optical system and projector". It
has 12 elements with 6 aspheric surfaces. The focal length is 5.18 mm at f/2, with a half field of
67.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | object distance |
|---|---|---|---|---|---|
| 1 | 5.18 | 2 | 67.7 | 31.25 | 400 |
| 2 | 5.18 | 2 | 67.7 | 31.1 | 1000 |
| 3 | 5.18 | 2 | 67.7 | 31.46 | 200 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.022 | 3 | 1.53116 / 56.0 | asphere |
| 2 | 27.864 | 10.39 | air | asphere |
| 3 | 52.663 | 1.8 | 1.835 / 43.0 |  |
| 4 | 17.161 | 9.24 | air |  |
| 5 | 173.32 | 2 | 1.835 / 43.0 |  |
| 6 | 24.92 | 4 | air |  |
| 7 | 70.934 | 3 | 1.53116 / 56.0 | asphere |
| 8 | 92.441 | d8 | air | asphere |
| 9 | 96.864 | 1.2 | 1.91082 / 35.3 |  |
| 10 | 19.559 | 4.5 | 1.71736 / 29.5 |  |
| 11 | -34.641 | 1.2 | 1.8515 / 40.8 |  |
| 12 | -103.445 | 0.1 | air |  |
| 13 | 50.565 | 3.2 | 1.53172 / 48.8 |  |
| 14 | -71.917 | 2 | air |  |
| 15 | infinity | 24 | air | stop |
| 16 | 52.312 | 3.5 | 1.58913 / 61.2 | asphere |
| 17 | -48.814 | 0.2 | air | asphere |
| 18 | 339.981 | 1.3 | 1.84666 / 23.8 |  |
| 19 | 16.274 | 5 | 1.497 / 81.5 |  |
| 20 | 85.688 | 0.2 | air |  |
| 21 | 30.847 | 6.2 | 1.618 / 63.3 |  |
| 22 | -32.882 | 3 | air |  |
| 23 | infinity | 23 | 1.51633 / 64.1 | plane plate |
| 24 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.1753E-05 | -3.3422E-09 | 6.1662E-13 | 0 |
| 2 | 0 | -6.8775E-06 | 4.4761E-08 | -5.9937E-11 | 0 |
| 7 | 0 | -4.8632E-05 | 3.2042E-07 | -1.2811E-09 | 0 |
| 8 | 0 | -4.5036E-05 | 2.6232E-07 | -1.5029E-09 | 1.3924E-12 |
| 16 | -0.595 | 4.2946E-06 | 1.981E-07 | -7.6998E-10 | 0 |
| 17 | 7.8691 | 2.8853E-05 | 2.0773E-07 | -8.1695E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | Table 1 |
| f_2 | focal length | position 2 | 5.18 | mm | 0.0207 | printed | Table 1 |
| f_3 | focal length | position 3 | 5.18 | mm | 0.0207 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Strong distortion on purpose: the text gives -30.0 % at the edge.
- The three positions are the picture distances 400, 1000 and 200 mm (standard, far, near); the lens
  is focused by the changing space. The focal length is printed for the first one.
- The table was read by an AI from the text of the patent and traced before it was taken.
