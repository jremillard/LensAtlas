# Lens of a hand-held bar code reader that focuses with a turning disk, 14 mm

- lens: US6098887A/table-1
- source: US6098887A
- example: Table I and Table II in text.md
- type: bar code reader lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 12
- object: finite
- focal_length_mm: 14.0016
- magnification: -0.216025
- wavelength_um: 0.546
- reading: AI

## Description

The lens of a hand-held reader for bar codes and printed square codes, by Robotic Vision Systems. It
has no moving lens. A disk with twelve plastic plates of different thickness turns behind the lens,
600 times a minute; each plate moves the focus to another distance, from 40 to 390 mm in front of
the window. The camera takes a picture through each plate until one is sharp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names only the materials. The indices here are at 546 nm: 1.5901 for polycarbonate,
  1.4938 for acrylic and 1.5187 for BK7. The first two are the usual ones and give the printed focal
  length and magnification to four digits.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Numerical aperture at the object 0.0160957.
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

| position | object distance | plate | d13 |
|---|---|---|---|
| 1 | 42 | 1.524 | 11.856 |
| 2 | 48.65 | 2.174 | 11.206 |
| 3 | 55.5 | 2.824 | 10.556 |
| 4 | 63.55 | 3.444 | 9.936 |
| 5 | 73.2 | 4.054 | 9.326 |
| 6 | 85 | 4.654 | 8.726 |
| 7 | 99.75 | 5.244 | 8.136 |
| 8 | 118.75 | 5.814 | 7.566 |
| 9 | 144.25 | 6.374 | 7.006 |
| 10 | 180 | 6.924 | 6.456 |
| 11 | 234.5 | 7.464 | 5.916 |
| 12 | 329 | 8.004 | 5.376 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.524 | 1.5901 | window |
| 2 | infinity | 16.3 | air |  |
| 3 | -79.8 | 2.2 | 1.5901 | lens 1 |
| 4 | -14.42 | 8.28 | air | asphere |
| 5 | -8.98 | 2 | 1.5901 | lens 2 |
| 6 | 3.67 | 0.355 | air |  |
| 7 | 6.8 | 2.2 | 1.4938 | lens 3 |
| 8 | -10.06 | 0.85 | air |  |
| 9 | -117 | 1.8 | 1.4938 | lens 4 |
| 10 | -4.5 | 0.6 | air |  |
| 11 | infinity | 0.45 | air | stop |
| 12 | infinity | plate | 1.5901 | plates on the focusing disk |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 1 | 1.5187 | filter, BK7 |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.8 | 1.5187 | cover glass of the sensor, BK7 |
| 17 | infinity | 1.1 | air |  |

Materials are the refractive index at 546 nm.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.602096E-04 | -8.809186E-07 | 6.144941E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 1 | 14.0016 | mm | 0.01 | printed | Eff. Focal Len. in Table I, text.md |
| magnification | magnification | position 1 | -0.216025 |  | 0.0005 | printed | Parax. Mag. in Table I, text.md |
| image_distance | paraxial distance of the image from surface 17 | position 1 | 1.1 | mm | 0.08 | printed | thickness of surface 18 in Table I, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed list has lost two lines at the window. The space between the window and the first
  lens, 16.3 mm, follows from the printed total length of 53.339 mm. With it the focal length is
  13.999 mm and the magnification -0.21599; 14.0016 and -0.216025 are printed.
- The positions are the twelve plates. The patent prints for each the range of distances in which it
  is sharp; the object distance here is the middle of the range (42 mm for the first one, as in
  Table I). The space behind the disk becomes shorter by the added thickness, because lens and
  sensor stand still. That proves itself: the calculated distances of best focus lie inside the
  printed ranges of all twelve plates.
- The printed radius of the stop is 1.2 mm.
- US6066857A has the same table.
- The table was read by an AI from the text of the patent and traced before it was taken.
