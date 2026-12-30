# DVD and CD-R lens, 2 cemented pieces, 3.6 mm, NA 0.6

- lens: US6498689B2/table-2
- source: US6498689B2
- example: Table 2 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.626
- wavelength_um: 0.65
- reading: AI

## Description

A lens by Fuji Photo Optical for reading and writing both DVD and CD-R, from the patent "Objective
lens for optical recording media and optical pickup apparatus using the same". It is made of 2
pieces cemented together. Their two materials have indices that cross over between red light (650
nm, DVD) and infrared light (780 nm, CD-R). So the cemented face bends the two colors in opposite
ways, and that makes up for the different thickness of the two discs.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.35.
- Field: not given in the text.
- Image plane: on the data layer, at the back of the disc.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6666 | 3 | 1.60702 | element 1, asphere |
| 2 | -2.0334 | 0.2 | 1.61761 | element 2, asphere |
| 3 | -6.6128 | 1.6049 | air | asphere |
| 4 | infinity | 0.6 | 1.58 | cover layer of the disc |
| 5 | infinity | -3.72745e-05 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 2.890149036E-03 | -5.183197858E-05 | 7.730867431E-06 | -8.318471494E-06 |
| 2 | -1.432978533 | -6.333291121E-03 | 2.713520032E-03 | -2.384937508E-04 | -2.29593528E-07 |
| 3 | -1 | 1.247164921E-02 | -4.894763831E-03 | 8.26584803E-04 | -5.954487753E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.626 | mm | 0.0145 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At 780 nm the indices are 1.60008, 1.59876. The focal length is then 3.6337 mm (printed 3.634).
  For the CD-R the beam is 3.27 mm wide (NA 0.45), and the disc is 1.2 mm thick.
- The table ends at the last lens face. The disc was added here: its thickness, 0.6 mm for DVD, is
  in the text, its index 1.58 is that of polycarbonate and not printed, and its distance is the
  paraxial focus. With it the light at the full opening meets within a few um, with both colors.
- In this patent a sphere has K = 1. The conic constant is one less. With the printed K = 0 the
  first face is a parabola. This was tested by tracing.
- The table was read by an AI from the text of the patent and traced before it was taken.
