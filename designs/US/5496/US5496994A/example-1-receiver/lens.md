# Lens of a range finder, light receiver, example 1

- lens: US5496994A/example-1-receiver
- source: US5496994A
- example: Table 1, in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 16.3288
- wavelength_um: 0.86
- reading: AI

## Description

A single plastic lens of an autofocus range finder for cameras, by Nikon. Infrared light (860 nm) of
a diode goes out through one lens, and a second lens 30 mm beside it finds the direction of the
reflected light. This is the lens in front of the detector.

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
| 1 | 8.2925 | 4.5 | 1.48423 | asphere |
| 2 | -139.04 | 13.5 | air |  |

The number in the material column is the index at 860 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.4388 | -4.3029E-05 | -1.1284E-09 | -6.5264E-11 | 7.2888E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.3288 | mm | 0.0653 | printed | Table 1 |
| image | distance from the last surface to the image | object at 4 m | 13.5 | mm | 0.054 | printed | Table 1 |

## Printed but not compared

- Focal distance for an object at infinity: 13.4339 mm.

## Notes

- The patent writes the formula of the asphere with k = 1 for a sphere. Here K = k - 1.
- r^4 term: the patent prints the power of ten as 10^-6. It must be 10^-4: with it all rays meet
  within 0.03 mm, with 10^-6 the edge of the lens focuses 0.3 mm too short. The same is true for all
  four lenses of the patent.
- Last thickness: the table prints 13.80, the list of values below it 13.5000. The trace gives
  13.501, so 13.5 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
