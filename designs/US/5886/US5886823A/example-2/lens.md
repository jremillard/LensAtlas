# Head-worn display, a lens in front of the eye and a concave mirror, 29.88 mm

- lens: US5886823A/example-2
- source: US5886823A
- example: Example 2 in text.md
- type: eyepiece, mirrors and lenses
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 29.88
- wavelength_um: 0.5876
- reading: AI

## Description

Optics of a head-worn display by Sony: a lens in front of the eye and a concave mirror. The eye sees
an enlarged picture of a small liquid crystal display 2 m in front of it.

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
| 1 | sphere | infinity | 25 | air | stop, pupil of the eye |
| 2 | even asphere | -66.832 | 5.4 | 1.49154 / 58 | element 1 |
| 3 | even asphere | -34.019 | 21.5 | air |  |
| 4 | even asphere | -66.618 | -25.42 | mirror | concave mirror |
| 5 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -100 | -1.6325E-04 | 1.55225E-07 | -2.4778E-09 | 3.832E-12 |
| 3 | -6.4617 | -1.376E-04 | 1.1462E-07 | -7.096E-10 | -1.5927E-12 |
| 4 | 7.2422 | 6.731E-06 | -8.3918E-10 | -1.665E-11 | 4.1881E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -29.88 | mm | 0.02 | printed | table of example 2, printed without sign |
| image | paraxial image from the last surface | object at the given distance | -25.42 | mm | 0.01 | printed | table of example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. A half mirror between the eye and the concave mirror turns the path to the
  side; it is left out here, so the axis is straight.
- The eye sees the picture 2000 in front of it. Traced from the eye, the light runs towards a point
  2000 behind surface 1, so the object distance is negative. The calculated picture falls on the
  display within 0.004.
- The patent prints B_4 = -0.83918E-08 (A6 of surface 4). It is taken as -0.83918E-09. As printed
  the beams are blurred by 0.4 at 12 degrees, with the smaller power five times less.
- The table was read by an AI from the text of the patent and traced before it was taken.
