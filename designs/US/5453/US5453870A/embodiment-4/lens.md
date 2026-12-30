# Laser scanning lens, 2 elements, 149.44 mm, embodiment 4

- lens: US5453870A/embodiment-4
- source: US5453870A
- example: Embodiment 4, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 149.44
- f_number: not given
- half_field_deg: 41.39
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical scanning system". A
turning polygon mirror sends a laser beam through it, and the lens draws a straight line with it at
an even speed, as in a laser printer. One face is bent differently along and across the line, and
its bending across the line changes along the line. The focal length is 149.44 mm along the scan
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
| 2 | -264.286 | 13.5 | 1.5192 | element 1, asphere |
| 3 | -60.962 | 90 | air | asphere |
| 4 | y: -600, x: 21.986 | 7.5 | 1.48617 | element 2, toroid |
| 5 | -569.411 | 57.1 | air | asphere, to the image |

Materials are an index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.1314 | -2.2898e-08 | 2.9964e-12 |
| 3 | -0.105 | 1.1902e-07 | -5.7086e-12 |
| 5 | 4.756 | -1.0336e-07 | 1.2215e-12 |

Radius across the scan line:

| surface | B1 | B2 | B3 | B4 | B5 | B6 |
|---|---|---|---|---|---|---|
| 4 | 3.93947e-07 | -2.2137e-06 | -9.56109e-10 | 1.23493e-10 | 7.16315e-14 | -5.63417e-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line |  | 149.44 | mm | 0.598 | printed | lens table of Embodiment 4 in text.md |
| f_x_element2 | focal length of element 2 across the scan line, at the middle, in air |  | 43.72 | mm | 0.262 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | 149.23 | mm | 0.597 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The light is parallel along the scan line. Across the line it comes from a line focus near the
  mirror, surface 1, so the lens then forms an image of the mirror face.
- Surface 1 is the mirror; the surfaces of the patent have numbers one lower than here.
- Check: parallel rays from the mirror meet along the scan line within 0.3 mm of the image plane at
  0, 70 and 100 % of the scan, and land within 0.5 mm of f times the angle. Across the line, rays
  from the mirror meet within 0.2 mm on the side of positive y.
