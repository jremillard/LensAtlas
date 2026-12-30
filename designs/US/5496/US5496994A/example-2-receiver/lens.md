# Lens of a range finder, light receiver, example 2

- lens: US5496994A/example-2-receiver
- source: US5496994A
- example: Table 2, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.5049
- wavelength_um: 0.86
- reading: AI

## Description

A single plastic lens of an autofocus range finder for cameras, by Nikon. Infrared light (860 nm) of
a diode goes out through one lens, and a second lens 30 mm beside it finds the direction of the
reflected light. This is the lens in front of the detector. The same lens, turned round, stands in
front of the diode.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 860 nm, the wavelength of the diode.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: 6.5.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5922 | 4 | 1.48423 | asphere |
| 2 | -559.9 | 12.9 | air |  |

The number in the material column is the index at 860 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3338 | -7.8781E-05 | -5.2652E-09 | -1.3717E-11 | -2.4369E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.5049 | mm | 0.062 | printed | Table 2 |
| image | distance from the last surface to the image | object at 4 m | 12.9 | mm | 0.0516 | printed | Table 2 |

## Printed but not compared

- Focal distance for an object at infinity: 12.8398 mm.

## Notes

- The patent writes the formula of the asphere with k = 1 for a sphere. Here K = k - 1.
- r^4 term: the patent prints the power of ten as 10^-6. It must be 10^-4: with it all rays meet
  within 0.03 mm, with 10^-6 the edge of the lens focuses 0.3 mm too short. The same is true for all
  four lenses of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
