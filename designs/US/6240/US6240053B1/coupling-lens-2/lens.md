# Anamorphic collimator that makes a laser beam round, f 12.5 and 30 mm

- lens: US6240053B1/coupling-lens-2
- source: US6240053B1
- example: Example 2 in text.md
- type: collimator lens
- elements: 1
- surfaces: anamorphic asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- wavelength_um: 0.635
- reading: AI

## Description

An anamorphic glass lens by Ricoh. It makes the beam of a laser diode parallel and round at the same
time, because it has different focal lengths in the two directions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 635 nm, as printed.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | y: 5.78511, x: 62.86178 | 8.33682 | 1.726879 | coupling lens, anamorphic asphere |
| 2 | y: 3.0978, x: -10.02826 | 11.8024 | air | anamorphic asphere |
| 3 | infinity | 0.0001575 | air |  |

Materials are the refractive index.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -72.44683 | 0.171136 | -3.23481E-07 | 5.71124E-10 | -2.56975E-07 | -1.66469E-12 | -27.9816 | -25.5397 | -1.41214 | 0.0514634 |
| 2 | 3.771989 | 0.678061 | 4.45838E-07 | -2.95592E-08 | -1.09379E-10 | 1.51651E-08 | 36.1759 | 11.1074 | -17.9133 | -1.17326 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the YZ plane |  | 30 | mm | 0.12 | printed | text.md |
| fx | focal length in the XZ plane |  | 12.5 | mm | 0.05 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: Dp of surface 2 is -0.117326E+1; the patent text has E-1. With E+1 the wave
  errors are 0.006 and 0.007 waves in the two planes, as printed in the patent (0.007); with E-1 the
  XZ plane has 0.13.
- The table is read backwards, as in the patent: the parallel side (towards the disc) comes first,
  the laser is the image.
- Focus behind the last face: 11.803 mm in the YZ plane, 11.802 mm in the XZ plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
