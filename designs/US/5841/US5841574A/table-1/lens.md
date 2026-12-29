# Aerial reconnaissance camera lens 1.8 m f/6 with mirrors, visible path

- lens: US5841574A/table-1
- source: US5841574A
- example: Table I, visible light, in text.md
- type: telescope, mirrors and lenses
- elements: 7
- surfaces: sphere, even asphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1828.8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens with a very long focal length for oblique photographs from an airplane, by Recon/Optical. Two
mirrors form a Cassegrain telescope. The round stop sits beside the axis, so the secondary mirror
covers no light. Behind the mirrors a beam splitter sends the infrared light to a second path. This
is the path for visible light, with five field lenses in front of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent has inches. All lengths and the aspheric terms were multiplied into mm (1 inch = 25.4
  mm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 304.8.
- Field: not given in the text.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 76.2 | air | stop, off the axis |
| 2 | even asphere | -1313.069256 | -405.1173 | mirror | primary mirror |
| 3 | conic | -748.733326 | 495.33048 | mirror | secondary mirror |
| 4 | sphere | infinity | 76.2 | air | plane of the beam splitter |
| 5 | sphere | 197.1167 | 12.7 | 1.8052 / 25.43 |  |
| 6 | sphere | 230.28402 | 27.56154 | air |  |
| 7 | sphere | -504.99264 | 12.98702 | 1.54814 / 45.75 |  |
| 8 | sphere | -232.73258 | 36.53282 | air |  |
| 9 | sphere | -189.1665 | 12.7 | 1.7552 / 27.58 |  |
| 10 | sphere | 959.93458 | 0.254 | air |  |
| 11 | sphere | 96.71558 | 12.7 | 1.54814 / 45.75 |  |
| 12 | sphere | 92.90304 | 23.23592 | air |  |
| 13 | sphere | 165.01364 | 41.91 | 1.68273 / 44.5 |  |
| 14 | sphere | 263.87298 | 19.55546 | air |  |
| 15 | sphere | infinity | 1.27 | 1.5168 / 64.17 | window |
| 16 | sphere | infinity | 1.27 | air |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.79349 | 2.329112E-11 | -2.801288E-18 | 1.310912E-23 | -2.527523E-29 |
| 3 | -5.741358 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1828.8 | mm | 9 | printed | text.md, "focal length of 72 inches" |
| bf | paraxial image from the last surface of the table |  | 1.27 | mm | 0.15 | printed | Table I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop of 12 inches lies 9.5 inches (241.3 mm) beside the axis of the mirrors and lenses. In
  this file it is centered. For the real lens, move the pupil by 241.3 mm.
- The patent gives 72 inches and 12 inches as typical for this kind of camera (f/6). The focal
  length that follows from Table I is 71.97 inches.
- Table I has the primary mirror with the radius 51.69564, without a minus sign. The text above it
  and Table II have -51.69564, and only that gives an image.
- The beam splitter is a mirror for the visible light, so the lenses stand on a folded axis in the
  camera.
- The infrared path of Table II is not included: it has a tilted plate, a cylinder lens that stands
  off the axis and a second stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
