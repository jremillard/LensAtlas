# Lenslet with grating for a flat camera, 3 mm, f/2

- lens: US5796522A/table-4
- source: US5796522A
- example: Table 4 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2
- wavelength_um: 0.5461
- reading: AI

## Description

One of the many small lenses of a flat camera by Eastman Kodak. Each lenslet sees a small part of
the scene; a second array puts the parts together. The front face is a sphere with a fine grating
that removes color errors, the back face is an asphere. The aperture stands in front.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 546.1 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.9083 | air | stop |
| 2 | 2.805 | 2.9999 | 1.51872 | element 1, diffractive |
| 3 | -2.417 | 1.704 | air | to the image, asphere |

The glass is BK7; its index at 546.1 nm is given.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 3.245E-02 | 4.534E-03 |

Diffractive terms, in mm of light path at 0.5461 µm:

| surface | C2 | C4 |
|---|---|---|
| 2 | -0.010584 | -0.0009572 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | paragraph 87 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the terms of the grating as 1.0584E-2 and 9.572E-4 without a sign. As light path
  they must be negative here: then the focal length is 2.9999 mm, with the other sign it is 3.237
  mm.
- The printed distance to the image is 1.704 mm. The paraxial focus is at 1.779 mm; the rays at the
  edge of the aperture meet about 0.08 mm before it.
- The table was read by an AI from the text of the patent and traced before it was taken.
