# Anamorphic coupling lens that makes a laser beam round, f 10 and 16 mm

- lens: US6240053B1/coupling-lens-4
- source: US6240053B1
- example: Example 4 in text.md
- type: collimator lens
- elements: 1
- surfaces: anamorphic asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- wavelength_um: 0.785
- reading: AI

## Description

An anamorphic glass lens by Ricoh. It makes the beam of a laser diode parallel and round at the same
time, because it has different focal lengths in the two directions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are those at 785 nm, as printed.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR ((1-DP)
  x² + (1+DP) y²)⁵.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | y: 3.4202, x: 6.03733 | 4 | 1.582 | coupling lens, anamorphic asphere |
| 2 | y: 3.07767, x: -124.56419 | 8.3473 | air | anamorphic asphere |
| 3 | infinity | 0.779704 | air |  |

Materials are the refractive index.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.401414 | -0.029733 | -0.000190041 | -7.32519E-06 | -9.85449E-07 | 4.70535E-08 | -0.506305 | 0.458993 | -1.60629 | -1.77419 |
| 2 | 100 | 1.018174 | 0.00269779 | -2.36192E-06 | -2.31896E-05 | 0.000156467 | 0.551269 | -4.90446 | 0.962925 | 0.520591 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the YZ plane |  | 16 | mm | 0.064 | printed | text.md |
| fx | focal length in the XZ plane |  | 10 | mm | 0.04 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness and the index are not printed for this example. With 4.0 mm and 1.582 (the values of
  example 3) both printed focal lengths come out.
- Misprint corrected: Bp of surface 2 is -4.90446; the patent text has -0.490446. With it the wave
  error is below 0.01 waves in both planes (the patent prints 0.003 and 0.004), as printed it is
  0.08 in the XZ plane.
- The text prints an object distance of 65 mm. In the direction of this table it is behind the lens:
  the light arrives converging to a point 65 mm behind surface 1, then the foci of the two planes
  agree within 0.003 mm. The numbers here are for parallel light.
- The table is read backwards, as in the patent: the parallel side (towards the disc) comes first,
  the laser is the image.
- Focus behind the last face: 9.127 mm in the YZ plane, 7.568 mm in the XZ plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
