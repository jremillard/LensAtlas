# Laser scanning lens, 3 elements, 134.89 mm, embodiment 1

- lens: US5453870A/embodiment-1
- source: US5453870A
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.89
- f_number: not given
- half_field_deg: 45.87
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical scanning system". A
turning polygon mirror sends a laser beam through it, and the lens draws a straight line with it at
an even speed, as in a laser printer. One face is bent differently along and across the line, and
its bending across the line changes along the line. The focal length is 134.89 mm along the scan
line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- y is along the scan line, x across it. Surface 6: along the line the profile is a circle with the
  radius y. Across the line it is a circle whose radius Rx changes along the line: 1/Rx(y) = 1/Rx +
  sum of B_n y^n, with Rx the printed radius x.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 45.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 37 | air | stop, polygon mirror |
| 2 | 2822 | 15.6 | 1.48617 | element 1, asphere |
| 3 | -105 | 2 | air |  |
| 4 | -270 | 13.3 | 1.48617 | element 2 |
| 5 | -107 | 52 | air |  |
| 6 | y: -710, x: 25.8 | 5 | 1.48617 | element 3, toroid |
| 7 | -632.8 | 74.64 | air | to the image |

Materials are an index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 4.12 | -1.34e-07 | 2.77e-11 | -3.16e-15 |

Radius across the scan line:

| surface | B1 | B2 | B4 |
|---|---|---|---|
| 6 | -2.178e-06 | -1.64e-06 | 7.52e-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line |  | 134.89 | mm | 0.54 | printed | lens table of Embodiment 1 in text.md |
| f_x_element3 | focal length of element 3 across the scan line, at the middle, in air |  | 51.12 | mm | 0.307 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 208.59 | mm | 0.834 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The light is parallel along the scan line. Across the line it comes from a line focus near the
  mirror, surface 1, so the lens then forms an image of the mirror face.
- Surface 1 is the mirror; the surfaces of the patent have numbers one lower than here.
- Check: parallel rays from the mirror meet along the scan line within 0.6 mm of the image plane at
  0, 70 and 100 % of the scan, and land within 0.5 mm of f times the angle. Across the line, rays
  from the mirror meet within 0.9 mm on the side of positive y.
