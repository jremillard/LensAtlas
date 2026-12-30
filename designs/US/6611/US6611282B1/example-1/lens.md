# Panoramic camera with two mirrors that sees 200 degrees up and down, example 1

- lens: US6611282B1/example-1
- source: US6611282B1
- example: Example One in text.md
- type: panoramic mirror lens
- elements: 2
- surfaces: sphere, conic, mirror, ideal lens
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -0.9
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera that sees all around, by Remote Reality. Its picture is a ring: it covers 360 degrees
around and 200 degrees from top to bottom. A hyperbolic mirror and an elliptic mirror share a focus,
so that the picture has one single viewpoint and can be turned into a normal flat picture without
errors. The image is sharp to 10 µm over the whole field without any correction.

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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image: surface 4, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | 25.658 | -50 | mirror | first mirror, hyperboloid |
| 2 | conic | 32.15 | 63 | mirror | second mirror, ellipsoid |
| 3 | ideal lens | infinity | 8.43 | air | camera lens, focal length 7, stop |
| 4 | sphere | infinity |  |  | image |

Both elements are mirrors.

| surface | K |
|---|---|
| 1 | -3.6205 |
| 2 | -0.2398 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| far_focus_2 | distance from the second mirror to its far focus, where all chief rays cross |  | 63 | mm | 0.01 | printed | place of the camera lens, text.md |
| confocal | distance from the first mirror to its far focus, minus the distance to the near focus of the second mirror |  | 0 | mm | 0.01 | printed | text: the two foci coincide, text.md |
| f | focal length of mirrors and camera lens |  | -0.9 | mm | 0.005 | printed | text of Example One, text.md |
| image_distance | paraxial distance of the image from the camera lens | object at infinity | 8.43 | mm | 0.01 | printed | text of Example One, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light runs along z to the first mirror, back to the second mirror and through a hole in the
  first mirror into the camera lens. The camera lens is given in the patent only by its focal
  length, so it is a thin lens here.
- Both mirrors look past the first one: light from 100° comes from behind the plane of the first
  mirror. All its chief rays aim at the near focus of the first mirror, 8.839 mm behind its vertex,
  so the picture has a single viewpoint.
- The patent gives the numbers of this lens in the text, not in a table.
- The table was read by an AI from the text of the patent and traced before it was taken.
