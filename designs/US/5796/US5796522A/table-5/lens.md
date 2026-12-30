# Relay lenslet for a flat camera, 0.5 mm

- lens: US5796522A/table-5
- source: US5796522A
- example: Table 5 in text.md
- type: relay lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5461
- reading: AI

## Description

One of the lenses of the second array of a flat camera by Eastman Kodak. It turns the small
upside-down picture of the first array around and puts it next to its neighbors on the sensor. The
front face is flat, the back face an asphere.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.19 from surface 1.
- Stop: surface 2.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.1
  at the object for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51872 | element 1 |
| 2 | -0.25936 | 1.548 | air | stop, to the image, asphere |

The glass is BK7; its index at 546.1 nm is given.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.32E+00 | 8.33E+02 | -2.16E+04 | 6.7373E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.002 | printed | paragraph 99 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed distance to the image is 1.548 mm. The paraxial image is at 1.653 mm; rays at the edge
  of the aperture meet before it.
- The table was read by an AI from the text of the patent and traced before it was taken.
