# Two-lens f-theta scanning lens for 780 nm, scan width 216 mm, all four faces aspheric

- lens: US6317246B1/example
- source: US6317246B1
- example: data of the scanning image forming lens, text.md
- type: laser scanning lens
- elements: 2
- surfaces: toroid, even asphere
- materials: plastic, index printed
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 36.8
- wavelength_um: 0.78
- reading: AI

## Description

A plastic scanning lens by Ricoh for a laser printer that writes several lines at once. The first
lens is aspheric and turned about the axis. The second is long and thin; its curve across the scan
line changes along the line, so the spot stays in focus on the whole width.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Toroid: the first radius is in the YZ plane (along the scan line), the second in the XZ plane. K
  and the terms A4 and so on of surfaces 3 and 4 hold along the scan line, with y in place of r.
- The radius across the scan line changes along it: r'(y) = r + D2 y² + D4 y⁴ + D6 y⁶ + D8 y⁸ + D10
  y¹⁰ + D12 y¹², with y along the scan line. The radius cell has r, the value on the axis.

## System

- Object: virtual, 887.22 behind surface 1 (light runs together towards a point 933 behind the
  turning mirror). Calculated, see the notes.
- Stop: 45.8 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 36.8 degrees.
- Image: surface 5, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -179.1 | 22 | 1.52441 | element 1, asphere |
| 2 | -62.7 | 52.1 | air | asphere |
| 3 | y: -340, x: -31.6 | 3.5 | 1.52441 | element 2, asphere |
| 4 | y: -680, x: -16.68 | 105.5 | air | to the drum, asphere |
| 5 | infinity |  |  | image |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.267 | 1.702E-07 | -3.926E-12 | -2.564E-13 | 4.493E-17 | 1.6923E-21 |
| 2 | -0.041 | 5.54E-07 | -4.239E-11 | 1.994E-14 | -3.779E-17 | 0 |
| 3 | -85 | -6.765E-08 | -7.694E-12 | -1.163E-15 | 1.593E-19 | 0 |
| 4 | 4.805 | -1.633E-07 | -7.019E-12 | -2.358E-16 | 1.879E-20 | 0 |

Radius across the scan line:

| surface | D2 | D4 | D6 | D8 | D10 | D12 |
|---|---|---|---|---|---|---|
| 3 | 1.506E-03 | -5.75E-07 | 5.131E-11 | 1.043E-14 | -6.061E-18 | 6.959E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| height | image height | chief ray at 36.814 degrees | 108 | mm | 0.3 | printed | writing angle 1.285 rad for a writing width of 216 mm, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon). The light goes straight on here, without the fold, and
  the scan angle is the field angle.
- The same lens is printed in US6185026B1. There D2 is -1.506E-3 and D6 is -5.131E-11, D8 has its
  minus sign in the power of ten, and A10 of surface 3 is -1.593E-19. With that A10 the focus along
  the scan line is 86 mm off at the end of the line.
- D8 of surface 3 is printed as 1.043E14. The minus sign of the power of ten is lost: The other
  print has 1.043E-14. With these signs the focus across the scan line stays within 2 mm of the drum
  over the whole width; with the signs of the other print it is 30 to 46 mm off at the end of the
  line.
- The text says that the coupling lenses make the light parallel. With parallel light the focus
  along the scan line lies 27 to 35 mm behind the drum. With light that runs together towards a
  point 933 mm behind the turning mirror it lies on the drum within 0.1 mm at all angles from 0 to
  36.8 degrees. So the lens was made for such light, and this distance is calculated, not printed.
- Across the scan line the light comes from a line focus on the turning mirror and meets again 0.1
  mm in front of the drum in the middle.
- Checked by a trace: spot at 29.33, 58.65, 88.01 and 108.00 mm for 10, 20, 30 and 36.8 degrees.
  That is the angle times 168.1 mm, and 216 mm divided by 1.285 is 168.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
