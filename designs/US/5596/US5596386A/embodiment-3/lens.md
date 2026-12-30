# Projection lens of an autofocus unit, a prism with curved faces, embodiment 3

- lens: US5596386A/embodiment-3
- source: US5596386A
- example: Embodiment 3, in text.md
- type: projection
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.972
- numerical_aperture: 0.3917
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of an autofocus unit by Olympus. It projects the light of a diode as a spot onto the object,
and a second lens beside it finds the direction of the spot. This one has a prism with curved faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index as the patent prints it. The line is not told.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 15.65.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.53313 | 12 | 1.49241 | asphere |
| 2 | infinity | 9 | 1.49241 | reflecting face of the prism |
| 3 | -15.91538 | 5.5 | air | asphere |
| 4 | infinity | 5 | air |  |

The number in the material column is the index.

| surface | K | A4 |
|---|---|---|
| 1 | -0.99906 | -3.12384E-06 |
| 3 | 1.563531 | 1.95972E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.972 | mm | 0.0799 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3, r^4: the patent prints -0.195972e-3. With it the edge of the light bundle focuses 3 mm
  too short; with +0.195972e-3 all rays meet within 0.05 mm at the printed distance of 5 mm. The
  minus sign is a misprint, and embodiment 4 has a plus sign at the same place.
- Straight drawing: the light is turned by 90 degrees at each flat face marked as reflecting. In the
  table they are planes in the glass.
- The lens is listed from the object, as in the patent. The light goes the other way, from the diode
  at the image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
