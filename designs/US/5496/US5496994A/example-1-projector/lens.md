# Lens of a range finder, light projector, example 1

- lens: US5496994A/example-1-projector
- source: US5496994A
- example: Table 1, in text.md
- type: projection
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 18.2687
- wavelength_um: 0.86
- reading: AI

## Description

A single plastic lens of an autofocus range finder for cameras, by Nikon. Infrared light (860 nm) of
a diode goes out through one lens, and a second lens 30 mm beside it finds the direction of the
reflected light. This is the lens in front of the diode.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 860 nm, the wavelength of the diode.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: 7.5.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.5991 | 4.5 | 1.48423 | asphere |
| 2 | -95.538 | 15.5592 | air |  |

The number in the material column is the index at 860 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.2336 | -6.4823E-05 | -2.6688E-09 | -3.6944E-11 | -2.9195E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.2687 | mm | 0.0731 | printed | Table 1 |
| image | distance from the last surface to the image | object at 4 m | 15.5592 | mm | 0.0622 | printed | Table 1 |

## Printed but not compared

- Focal distance for an object at infinity: 15.4746 mm.

## Notes

- The patent writes the formula of the asphere with k = 1 for a sphere. Here K = k - 1.
- The patent lists the lens from the diode. It is turned round here, so that the light comes from
  the object, 4 m away. The 1.35 mm plastic cover of the diode was left out: with it the diode sits
  14.5 mm behind the lens.
- r^4 term: the patent prints the power of ten as 10^-6. It must be 10^-4: with it all rays meet
  within 0.03 mm, with 10^-6 the edge of the lens focuses 0.3 mm too short. The same is true for all
  four lenses of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
