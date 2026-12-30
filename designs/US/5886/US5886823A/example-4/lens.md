# Head-worn display, a concave mirror and a lens in front of the display, 26 mm

- lens: US5886823A/example-4
- source: US5886823A
- example: Example 4 in text.md
- type: eyepiece, mirrors and lenses
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 26
- wavelength_um: 0.5876
- reading: AI

## Description

Optics of a head-worn display by Sony: a concave mirror and a lens in front of the display. The eye
sees an enlarged picture of a small liquid crystal display 2 m in front of it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of -2000 from surface 1.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/7 for drawings.
- Field: not given in the text.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 46.5 | air | stop, pupil of the eye |
| 2 | even asphere | -62.822 | -23.5 | mirror | concave mirror |
| 3 | even asphere | 168.47 | -4.45 | 1.49154 / 58 | element 1 |
| 4 | even asphere | 10.624 | -3.79 | air |  |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.2636 | 3.1847E-07 | -5.6388E-09 | 1.559E-11 | -1.552E-14 |
| 3 | 86.326 | -3.3159E-04 | 1.7386E-06 | 6.3414E-09 | -6.2092E-11 |
| 4 | -0.559 | -1.02E-03 | 9.8432E-06 | -4.1761E-08 | 3.341E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -26 | mm | 0.01 | printed | table of example 4, printed without sign |
| image | paraxial image from the last surface | object at the given distance | -3.79 | mm | 0.01 | printed | table of example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. A half mirror between the eye and the concave mirror turns the path to the
  side; it is left out here, so the axis is straight.
- The eye sees the picture 2000 in front of it. Traced from the eye, the light runs towards a point
  2000 behind surface 1, so the object distance is negative. The calculated picture falls on the
  display within 0.004.
- The patent prints D_3 = +0.62092E-10 (A10 of surface 3). It is taken as negative: the beams at 8
  and 12 degrees are then four times as sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
