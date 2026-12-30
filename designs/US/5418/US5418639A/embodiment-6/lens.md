# Laser scanning lens, 2 elements

- lens: US5418639A/embodiment-6
- source: US5418639A
- example: Sixth embodiment, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

A lens for laser printers, by Konica, made of two lenses. The beam moves evenly over the drum while
the mirror turns. Toric surfaces give it a different power across the scan line: there it images the
mirror facet onto the drum, so that a tilted facet does no harm. The table runs from the turning
mirror to the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 28.7 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -44.23 | 6.5 | 1.48595 |  |
| 2 | even asphere | -30.43 | 60 | air | asphere |
| 3 | toroid | y: -175, x: 32.627 | 3 | 1.48595 |  |
| 4 | even asphere | -281.067 | 139.2 | air | asphere |
| 5 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.44007 | -1.5879E-07 | -4.5351E-10 | -1.0179E-14 | 2.9467E-20 |
| 4 | -5.0046 | -5.5585E-07 | 5.9331E-11 | -1.1715E-14 | 7.7691E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_across | magnification across the scan line, from the turning mirror to the drum | size, without sign | 1.79 |  | 0.04 | printed | embodiment 6, lateral magnification, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon), at the printed distance in front of the first lens. The
  light goes straight on here, without the fold, and the scan angle is the field angle.
- The patent says how the radius across the scan line changes along surface 3: k(+) = 0.016099 on
  one side and k(-) = -0.023156 on the other. This change is not in the prescription, only the
  radius on the axis.
- Two misprints were corrected. The term A6 of surface 4 is printed with a minus sign (-0.59331 x
  10^-10); then the beam misses its place on the drum by 7 mm at 30 degrees. With a plus sign the
  scan is even and the focus lies in one plane.
- The distance to the drum is printed as 142.2 mm. At all scan angles the focus along the scan line
  lies at 139.1 to 139.2 mm, so 139.2 mm is taken.
- Across the scan line the turning mirror is imaged onto the drum with a magnification of -1.76: the
  image lies 139.6 mm behind the lens, the drum 139.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
