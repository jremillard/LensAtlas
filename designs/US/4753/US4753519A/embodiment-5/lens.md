# Projection television lens with liquid cooling, 100 mm F/0.99, embodiment 5

- lens: US4753519A/embodiment-5
- source: US4753519A
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 0.99
- magnification: -0.142
- wavelength_um: 0.546
- reading: AI

## Description

A very fast lens for a television that throws the picture of a small tube on a large screen, by
Matsushita. It has only three lenses, the middle one of glass. A clear liquid between the last lens
and the tube cools the tube and stops reflections. The patent gives the dimensions for a focal
length of 100.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- K and A4 to A10 are K, D, E, F and G of the patent.

## System

- Object at a distance of 857.2464 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.921 | 19.08 | 1.494/57.2 | asphere |
| 2 | -813.559 | 63.02 | air | asphere |
| 3 | 139.699 | 13.88 | 1.591/61.0 |  |
| 4 | -187.594 | 50.42 | air |  |
| 5 | -44.236 | 3.47 | 1.494/57.2 | asphere |
| 6 | infinity | 4.77 | 1.40/58 | liquid |
| 7 | infinity | 9.8 | 1.507/50.7 | face plate of the tube |
| 8 | -2038.307 | 0 | air | phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.525626 | -2.24405E-07 | 5.74635E-11 | -2.46801E-14 | 1.51322E-18 |
| 2 | 0 | -2.9359E-08 | 5.7343E-11 | -2.077E-14 | 1.67919E-18 |
| 5 | -3.6078 | -4.72438E-06 | 1.80837E-09 | -7.86544E-13 | 1.76583E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| image | distance from the last surface to the paraxial image | magnification -0.142 | 0 | mm | 1 | printed | table: the last surface is the phosphor |

## Printed but not compared

- f/f_1, f/f_2 and f/f_3, the powers of the three lenses. The first two follow from the table.

## Notes

- Object distance: calculated from the printed magnification. The light is traced from the screen to
  the tube, as the table is printed.
- The paraxial image lies 0.26 behind the phosphor, the best focus for the full aperture about at
  the phosphor (focal length 100).
- The table was read by an AI from the text of the patent and traced before it was taken.
