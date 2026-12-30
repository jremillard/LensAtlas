# Disc lens of glass with a molded aspheric coating, f 3.30 mm, NA 0.6

- lens: US6052237A/annular-part
- source: US6052237A
- example: First embodiment, annular part of the lens
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.65
- reading: AI

## Description

The lens of a player for DVD and CD, by Philips. A thin layer of plastic on a glass lens with one
flat side gives the front its aspheric shape. The ring outside is corrected for the thin cover of
the DVD. The middle, not given here, is changed by a fraction of a micrometer so that it also reads
the CD.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The front surface is printed as a polynomial only: z = a2 r² + a4 r⁴ and so on. So its radius is
  infinite here and A2 gives the curvature.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.96.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.024 | 1.566 | coating of Diacryl, asphere |
| 2 | 2.516 | 1.85 | 1.6991 | glass body |
| 3 | infinity | 1.82 | air |  |
| 4 | infinity | 0.6 | 1.58 | disc |
| 5 | infinity | 0 | air |  |

Materials are given by their refractive index.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.211185E-01 | 4.06762E-03 | -1.517E-05 | -5.14E-06 | -3.48E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.01 | printed | data of the first embodiment |
| bf | image distance from the back face of the disc |  | 0 | mm | 0.01 | printed | free working distance of 1.82 mm and disc of 0.6 mm |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The part of the lens inside r = 1.089 mm has another shape: the same surface plus a small
  ring-shaped step that the patent gives as a Zernike polynomial. LensAtlas has no form for a
  surface with two zones. This file is the outer ring, 1.089 to 1.98 mm, continued to the middle.
- Real rays through the ring meet the axis within 0.9 µm at the back of the disc of 0.6 mm.
- The thickness of the glass body is printed as 1.85 mm on the axis, without saying whether the
  coating is part of it. 1.85 mm for the glass alone puts the image on the disc (0.001 mm off).
- The patent prints the thickness of the coating: 24 µm on the axis, 0.6 µm at 1.30 mm and 44 µm at
  1.98 mm. The table gives 24, 0.7 and 64 µm; the last number does not fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
