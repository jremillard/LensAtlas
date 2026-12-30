# DVD and CD-R lens, 3 cemented pieces, 3.6 mm, NA 0.6

- lens: US6498689B2/table-5
- source: US6498689B2
- example: Table 5 in text.md
- type: optical disc lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.602
- wavelength_um: 0.65
- reading: AI

## Description

A lens by Fuji Photo Optical for reading and writing both DVD and CD-R, from the patent "Objective
lens for optical recording media and optical pickup apparatus using the same". It is made of 3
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
- Entrance pupil diameter 4.32.
- Field: not given in the text.
- Image plane: on the data layer, at the back of the disc.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.6509 | 0.1 | 1.61761 | element 1, asphere |
| 2 | 2.3346 | 2.9 | 1.60702 | element 2 |
| 3 | -3.3411 | 0.2 | 1.61761 | element 3 |
| 4 | -6.6128 | 1.5841 | air | asphere |
| 5 | infinity | 0.6 | 1.58 | cover layer of the disc |
| 6 | infinity | 4.60603e-05 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 3.002024251E-03 | -4.479052221E-05 | 9.071357422E-06 | -8.541161981E-06 |
| 4 | -1 | 1.272616937E-02 | -5.067044944E-03 | 8.661727278E-04 | -6.301100124E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.602 | mm | 0.0144 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At 780 nm the indices are 1.59876, 1.60008, 1.59876. The focal length is then 3.6206 mm (printed
  3.621). For the CD-R the beam is 3.26 mm wide (NA 0.45), and the disc is 1.2 mm thick.
- The table ends at the last lens face. The disc was added here: its thickness, 0.6 mm for DVD, is
  in the text, its index 1.58 is that of polycarbonate and not printed, and its distance is the
  paraxial focus. With it the light at the full opening meets within a few um, with both colors.
- In this patent a sphere has K = 1. The conic constant is one less. With the printed K = 0 the
  first face is a parabola. This was tested by tracing.
- The table was read by an AI from the text of the patent and traced before it was taken.
