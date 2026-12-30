# DVD and CD-R lens, 2 cemented pieces, 3.6 mm, NA 0.6

- lens: US6498689B2/table-3
- source: US6498689B2
- example: Table 3 in text.md
- type: optical disc lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.605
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
- Entrance pupil diameter 4.33.
- Field: not given in the text.
- Image plane: on the data layer, at the back of the disc.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9106 | 0.1 | 1.71897 | element 1, asphere |
| 2 | 2.1322 | 3.1 | 1.70202 | element 2 |
| 3 | -10.1102 | 1.6031 | air | asphere |
| 4 | infinity | 0.6 | 1.58 | cover layer of the disc |
| 5 | infinity | 1.71841e-05 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 2.237489116E-03 | -7.233666142E-05 | 4.6926856E-07 | -5.810314248E-06 |
| 3 | -1 | 6.418904979E-03 | -3.438843543E-03 | 5.734468432E-04 | -3.855619631E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.605 | mm | 0.0144 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At 780 nm the indices are 1.6968, 1.69895. The focal length is then 3.5942 mm (printed 3.594). For
  the CD-R the beam is 3.23 mm wide (NA 0.45), and the disc is 1.2 mm thick.
- The table ends at the last lens face. The disc was added here: its thickness, 0.6 mm for DVD, is
  in the text, its index 1.58 is that of polycarbonate and not printed, and its distance is the
  paraxial focus. With it the light at the full opening meets within a few um, with both colors.
- In this patent a sphere has K = 1. The conic constant is one less. With the printed K = 0 the
  first face is a parabola. This was tested by tracing.
- The table was read by an AI from the text of the patent and traced before it was taken.
