# Laser scanning lens, 2 elements, 149.5 mm, embodiment 3

- lens: US5453870A/embodiment-3
- source: US5453870A
- example: Embodiment 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 149.5
- f_number: not given
- half_field_deg: 41.39
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical scanning system". A
turning polygon mirror sends a laser beam through it, and the lens draws a straight line with it at
an even speed, as in a laser printer. One face is bent differently along and across the line, and
its bending across the line changes along the line. The focal length is 149.5 mm along the scan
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
- Half field: 41.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 31.8 | air | stop, polygon mirror |
| 2 | -228 | 13.5 | 1.48617 | element 1, asphere |
| 3 | -56.8 | 21 | air | asphere |
| 4 | y: -218, x: 27.34 | 7 | 1.48617 | element 2, toroid |
| 5 | -202.7 | 128.3 | air | asphere, to the image |

Materials are an index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 2.01 | -7.32e-07 | 5.56e-11 |
| 3 | 0.192 | 4.49e-07 | 8.64e-11 |
| 5 | 4.28 | -3.91e-07 | 4.59e-13 |

Radius across the scan line:

| surface | B1 | B2 | B3 | B4 | B5 | B6 |
|---|---|---|---|---|---|---|
| 4 | -7.62e-06 | -4.89e-06 | -4.56e-09 | 5.32e-10 | 1.11e-12 | -2.47e-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line |  | 149.5 | mm | 0.598 | printed | lens table of Embodiment 3 in text.md |
| f_x_element2 | focal length of element 2 across the scan line, at the middle, in air |  | 50.05 | mm | 0.3 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 151.68 | mm | 0.607 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The light is parallel along the scan line. Across the line it comes from a line focus near the
  mirror, surface 1, so the lens then forms an image of the mirror face.
- Surface 1 is the mirror; the surfaces of the patent have numbers one lower than here.
- Check: parallel rays from the mirror meet along the scan line within 0.8 mm of the image plane at
  0, 70 and 100 % of the scan, and land within 0.4 mm of f times the angle. Across the line, rays
  from the mirror meet within 2.0 mm on the side of positive y, and up to 12 mm away on the other
  side.
- The table has terms of odd powers of y, so the two halves of the line differ. The patent does not
  say how the mirror face and the beam lie, and the turning polygon moves its face a little; this is
  left out here.
