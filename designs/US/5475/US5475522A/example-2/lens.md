# Scanning mirror of a laser printer in place of an f-theta lens, 100 mm, example 2

- lens: US5475522A/example-2
- source: US5475522A
- example: Concrete Example 2 in text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid, mirror, sphere
- materials: refractive index
- configurations: 1
- object: finite
- focal_length_mm: 100
- half_field_deg: 50
- wavelength_um: 0.78
- reading: AI

## Description

A curved mirror by Ricoh that does the work of the f-theta lens in a laser printer. It has the shape
of a barrel cut open: the curve along the scan line is turned about an axis parallel to that line.
The turning polygon sends the beam to the mirror, which focuses it on the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Light goes to the right first. After the mirror it goes to the left, and the thickness is
  negative.
- y runs along the scan line, x across it.
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. The
  terms of the aspheric table are for the YZ plane, with r = y. The curve along the scan line is
  turned about an axis parallel to y at the distance of the second radius.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -564.933 from surface 1.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 2 mm
  for drawings.
- Half field: 50 degrees.
- Wavelengths: 0.78 um. The main one is 0.78 um.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 65.973 | air | stop, turning mirror (polygon) |
| 2 | toroid | y: -200, x: -75.53 | -83.305 | mirror | asphere |
| 3 | sphere | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K |
|---|---|
| 2 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of the mirror along the scan line (y) |  | 100 | mm | 0.01 | printed | text before Concrete Example 1 |
| image_distance | distance of the focus along the scan line from surface 2, on the axis |  | 83.305 | mm | 0.15 | printed | d_1 in Concrete Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first row is the turning mirror (polygon). The light goes straight on here, without the fold,
  and the scan angle is the field angle.
- The patent prints S_0 = 498.96, the point where the beam would come together, counted from the
  curved mirror. From the turning mirror this is 564.933 mm. It is a virtual object, and its
  distance is negative.
- Left out: a cylinder lens in front of the turning mirror, 3.854 mm thick with the index 1.51118,
  whose first face has the radius 20.655 across the scan line and whose other radii are infinite. It
  stands 35.324 mm in front of the mirror. By calculation its focus falls on the turning mirror
  within 0.02 mm, which proves the numbers.
- Along the scan line the focus lies within 7.3 mm of the drum at 0, 25 and 50 degrees. Across it,
  it lies 5.0 mm behind the drum at the middle and 0.6 mm behind it at 50 degrees, for a line of
  light on the turning mirror.
- The patent does not print the wavelength. The index of 1.51118 is that of the glass BK7 at 780 nm.
- The edge of the scan would be sharper with a conic constant near -0.1; the printed -1.0 is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
