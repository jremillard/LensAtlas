# Laser scanning lens, 2 elements, 180 mm, f/70

- lens: US5646767A/table-7
- source: US5646767A
- example: Table 7, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- f_number: 70
- half_field_deg: 34.38
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer, by Asahi Optical (Pentax), made of two lenses. Toric surfaces
give it a different power across the scan line: there it images the mirror facet onto the drum, so
that a tilted facet does no harm. The table runs from the turning mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 40 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.38 degrees.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 2049.31 | 14 | 1.48617 | asphere |
| 2 | sphere | -89.55 | 105 | air |  |
| 3 | toroid | y: -744, x: 26.25 | 5 | 1.48617 |  |
| 4 | even asphere | -1093.55 | 69.27 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.4606 | -2.99513E-07 | 1.06203E-10 | -1.90963E-14 |
| 4 | -0.513 | -5.97983E-08 | 1.25074E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length along the scan line (y) |  | 180 | mm | 0.72 | printed | data of Table 7, in text.md |
| bf | paraxial image along the scan line, from the last surface |  | 69.27 | mm | 0.277 | printed | data of Table 7, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- A bar stands 100.0 mm behind surface 2. It catches light that the lens faces throw back. It is
  left out here; the space is the sum of both parts.
- A6 of surface 1 is printed 1.06203e-11. With it the picture bends away by 38 mm at the end of the
  scan. With 1.06203e-10 it is flat within 0.5 mm.
- The first lens is shifted by 1.00 mm and tilted by 0.4 degrees across the scan line, which
  straightens the scan line. The table here is the lens without shift and tilt.
- Check of the scan: at 11.46, 22.92 and 34.38 degrees the beam lands at 36.0, 72.0 and 108.0 mm;
  the focal length times the angle gives 36.0, 71.9 and 107.9 mm.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -0.606:
  the image lies 72.6 mm behind the lens, the drum 69.3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
