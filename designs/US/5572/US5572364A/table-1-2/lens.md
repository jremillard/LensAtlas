# Projection television lens with 6 lenses, two of them plastic, for a curved tube, embodiment 2

- lens: US5572364A/table-1-2
- source: US5572364A
- example: embodiment 2 (Table 1.2), in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.05
- half_field_deg: 40.0
- wavelength_um: 0.543
- reading: AI

## Description

A lens for a projection television, by Mitsubishi Electric. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. Two of
the lenses are plastic with aspheric surfaces, the strong ones are glass, so warmth hardly shifts
the focus. The space between the last lens and the tube is filled with a cooling liquid. The inside
of the tube is curved. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (543 nm); the Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 660.99 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 66.56.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 370.46 | 5.54 | 1.62443 / 36.4 |  |
| 2 | 153.91 | 0.18 | air |  |
| 3 | 58.75 | 6 | 1.49425 / 55.4 | asphere |
| 4 | 111.72 | 18.11 | air | asphere |
| 5 | 58.41 | 11.61 | 1.59161 / 61.3 |  |
| 6 | 308.14 | 5.63 | air |  |
| 7 | 259.51 | 8.3 | 1.59161 / 61.3 |  |
| 8 | -139.1 | 10.2 | air |  |
| 9 | -117.71 | 6 | 1.49425 / 55.4 | asphere |
| 10 | -67 | 25.54 | air | asphere |
| 11 | -38.61 | 3.77 | 1.62443 / 36.4 | asphere |
| 12 | -38.76 | 7.1 | 1.42601 / 73.2 |  |
| 13 | infinity | 14.1 | 1.5398 / 56.6 |  |
| 14 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.432574 | 5.88338E-08 | -1.78293E-09 | 8.86998E-13 | -1.26176E-16 |
| 4 | 0.682005 | 8.3251E-07 | -1.18E-09 | 6.65665E-13 | 1.15802E-16 |
| 9 | 7.411288 | -8.83314E-07 | 1.4532E-09 | 1.98898E-12 | -5.86198E-16 |
| 10 | -3.168218 | -3.4874E-07 | 4.93225E-10 | 2.7252E-12 | -1.84828E-16 |
| 11 | 0.286976 | -3.44447E-06 | 5.21871E-09 | 5.79806E-12 | 2.80143E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.117 |  | 0.000468 | printed | text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 1.34 | printed | Table 1.2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification of
  0.117.
- The F-number 1.05 and the field angle of 40 degrees are printed for the first embodiment and taken
  for all four of its kind. The entrance pupil follows from the calculated focal length of 69.89 mm.
- The paraxial image lies 1 mm behind the phosphor. Rays further out, which carry most of the light,
  meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
