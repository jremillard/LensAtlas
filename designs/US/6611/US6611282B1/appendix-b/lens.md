# Panoramic camera with two mirrors that sees 200 degrees up and down, appendix B

- lens: US6611282B1/appendix-b
- source: US6611282B1
- example: Appendix B in text.md
- type: panoramic mirror lens
- elements: 2
- surfaces: sphere, conic, mirror, ideal lens
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A camera that sees all around, by Remote Reality. Its picture is a ring: it covers 360 degrees
around and 200 degrees from top to bottom. A hyperbolic mirror and an elliptic mirror share a focus,
so that the picture has one single viewpoint and can be turned into a normal flat picture without
errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- All surfaces are mirrors, so the lens is the same at all wavelengths.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Aperture: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Half field: 100 degrees.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | 15.0217 | -29.458299 | mirror | first mirror, hyperboloid |
| 2 | conic | 17.0217 | 35.125948 | mirror | second mirror, ellipsoid |
| 3 | ideal lens | infinity | 7.9923 | air | camera lens, focal length 6, stop |
| 4 | sphere | infinity |  |  | image |

Both elements are mirrors.

| surface | K |
|---|---|
| 1 | -3.32769 |
| 2 | -0.265647 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| far_focus_2 | distance from the second mirror to its far focus, where all chief rays cross |  | 35.126 | mm | 0.001 | printed | place of the camera lens, text.md |
| confocal | distance from the first mirror to its far focus, minus the distance to the near focus of the second mirror |  | 0 | mm | 0.01 | printed | text: the two foci coincide, text.md |
| image_distance | paraxial distance of the image from the camera lens | object at infinity | 7.9923 | mm | 0.001 | printed | magnification m of the camera lens, -0.33204555, and its focal length 6, text.md |
| beta_3 | angle of the chief ray in the camera, absolute value | field angle 100 degrees | 12.692 | deg | 0.01 | printed | Appendix B, text.md |
| mirror_diameter | two times the height of the chief ray on the first mirror | field angle 100 degrees | 43.304 | mm | 0.02 | printed | Appendix B, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs along z to the first mirror, back to the second mirror and through a hole in the
  first mirror into the camera lens. The camera lens is given in the patent only by its focal
  length, so it is a thin lens here.
- Both mirrors look past the first one: light from 100° comes from behind the plane of the first
  mirror. All its chief rays aim at the near focus of the first mirror, 5.319 mm behind its vertex,
  so the picture has a single viewpoint.
- The patent gives this lens as a worked example of its formulas; the distances are the results
  printed there.
- The table was read by an AI from the text of the patent and traced before it was taken.
