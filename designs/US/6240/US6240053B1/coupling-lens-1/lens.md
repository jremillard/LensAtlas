# Anamorphic collimator that makes a laser beam round, f 20 and 30 mm

- lens: US6240053B1/coupling-lens-1
- source: US6240053B1
- example: Example 1 in text.md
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
| 1 | y: 6.4485, x: 31.37083 | 5.9144 | 1.726879 | coupling lens, anamorphic asphere |
| 2 | y: 5.62131, x: -24.9426 | 18.4156 | air | anamorphic asphere |
| 3 | infinity | 0.002783 | air |  |

Materials are the refractive index.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -6.655035 | 0.16028 | -5.09955E-06 | -1.19283E-06 | 4.66601E-07 | -3.60245E-08 | -4.39089 | 0.841915 | 0.45852 | 0.436494 |
| 2 | 0.83945 | 1.860382 | -1.79779E-07 | 4.80492E-08 | -2.501E-10 | 1.44679E-07 | 30.9997 | -1.74237 | 5.60766 | 0.160343 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the YZ plane |  | 30 | mm | 0.12 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints a focal length of 25 mm in the XZ plane. The table gives 20.00 mm, and only then
  the focus is at the same place in both planes (18.413 and 18.418 mm). So 25 is taken as a misprint
  for 20.
- Misprint corrected: Kx of surface 1 is -6.655035; the patent text has -0.655035. With this change
  of one digit the wave error in the XZ plane falls from 0.036 to below 0.001 waves; the patent
  prints 0.004 for both planes.
- The table is read backwards, as in the patent: the parallel side (towards the disc) comes first,
  the laser is the image.
- Focus behind the last face: 18.418 mm in the YZ plane, 18.413 mm in the XZ plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
