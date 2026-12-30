# Laser scanning lens, 2 elements, 134.98 mm, embodiment 5

- lens: US5453870A/embodiment-5
- source: US5453870A
- example: Embodiment 5, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 134.98
- f_number: not given
- half_field_deg: 45.87
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical scanning system". A
turning polygon mirror sends a laser beam through it, and the lens draws a straight line with it at
an even speed, as in a laser printer. One face is bent differently along and across the line, and
its bending across the line changes along the line. The focal length is 134.98 mm along the scan
line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- y is along the scan line, x across it. Surface 4: along the line the profile is a circle with the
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
| 1 | infinity | 34 | air | stop, polygon mirror |
| 2 | 1986 | 10.9 | 1.48617 | element 1, asphere |
| 3 | -98.1 | 3 | air | asphere |
| 4 | y: -331, x: 22.34 | 9.9 | 1.48617 | element 2, toroid |
| 5 | -127.2 | 129.26 | air | asphere, to the image |

Materials are an index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 2.27 | -2.34e-07 | -2.86e-12 |
| 3 | 0.448 | 7.31e-07 | -2.32e-10 |
| 5 | 0.578 | -4.57e-07 | 8.76e-11 |

Radius across the scan line:

| surface | B1 | B2 | B3 | B4 | B5 | B6 |
|---|---|---|---|---|---|---|
| 4 | -3.18e-05 | -1.258e-05 | -1.78e-09 | 3.51e-09 | 2.26e-12 | -4.96e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line |  | 134.98 | mm | 0.54 | printed | lens table of Embodiment 5 in text.md |
| f_x_element2 | focal length of element 2 across the scan line, at the middle, in air |  | 39.95 | mm | 0.24 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The light is parallel along the scan line. Across the line it comes from a line focus near the
  mirror, surface 1, so the lens then forms an image of the mirror face.
- Surface 1 is the mirror; the surfaces of the patent have numbers one lower than here.
- Check: parallel rays from the mirror meet along the scan line within 1.0 mm of the image plane at
  0, 70 and 100 % of the scan, and land within 0.4 mm of f times the angle. Across the line, rays
  from the mirror meet within 2.5 mm on the side of positive y, and up to 24 mm away on the other
  side.
- The table has terms of odd powers of y, so the two halves of the line differ. The patent does not
  say how the mirror face and the beam lie, and the turning polygon moves its face a little; this is
  left out here.
- Table 14 calls the last aspheric surface the "14th lens surface". The lens has four, and the text
  says that the fourth is aspheric.
