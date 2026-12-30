# Head-worn display, a single concave mirror, 30 mm

- lens: US5886823A/example-3
- source: US5886823A
- example: Example 3 in text.md
- type: eyepiece, mirror
- elements: 1
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30
- wavelength_um: 0.5876
- reading: AI

## Description

Optics of a head-worn display by Sony: a single concave mirror. The eye sees an enlarged picture of
a small liquid crystal display 2 m in front of it.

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
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 46.5 | air | stop, pupil of the eye |
| 2 | even asphere | -60 | -29.55 | mirror | concave mirror |
| 3 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -7.9543 | -4.8736E-06 | 4.8657E-09 | -1.2418E-11 | 1.5767E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | paraxial image from the last surface | object at the given distance | -29.55 | mm | 0.01 | printed | table of example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is given from the eye to the display. The real light goes the other way, from the
  display to the eye. A half mirror between the eye and the concave mirror turns the path to the
  side; it is left out here, so the axis is straight.
- The eye sees the picture 2000 in front of it. Traced from the eye, the light runs towards a point
  2000 behind surface 1, so the object distance is negative. The calculated picture falls on the
  display within 0.004.
- The patent prints the focal length 27.00 for this example. The mirror radius of 60 gives 30.00.
  The printed distance to the display fits 30.00 and the image at 2000 exactly, so the printed 27.00
  (the value of example 1) is wrong.
- The table was read by an AI from the text of the patent and traced before it was taken.
