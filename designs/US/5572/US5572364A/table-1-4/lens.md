# Projection television lens with 6 lenses, two of them plastic, for a curved tube, embodiment 4

- lens: US5572364A/table-1-4
- source: US5572364A
- example: embodiment 4 (Table 1.4), in text.md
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

- Object at a distance of 661.07 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 66.73.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 273.59 | 5.54 | 1.62443 / 36.4 |  |
| 2 | 161.39 | 0.18 | air |  |
| 3 | 60.58 | 6 | 1.49425 / 55.4 | asphere |
| 4 | 85.14 | 18.55 | air | asphere |
| 5 | 58.54 | 11.61 | 1.59161 / 61.3 |  |
| 6 | 399.48 | 6.77 | air |  |
| 7 | 194.92 | 8.71 | 1.59161 / 61.3 |  |
| 8 | -160.79 | 9.86 | air |  |
| 9 | -122.49 | 6 | 1.49425 / 55.4 | asphere |
| 10 | -67.27 | 26.12 | air | asphere |
| 11 | -39.98 | 3.77 | 1.62443 / 36.4 | asphere |
| 12 | -43.82 | 7.1 | 1.42601 / 73.2 |  |
| 13 | infinity | 14.1 | 1.5398 / 56.6 |  |
| 14 | -350 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.94727 | -3.50375E-07 | -1.92018E-09 | 9.50511E-13 | -8.42531E-17 |
| 4 | -1.991047 | 3.2686E-07 | -1.05073E-09 | 5.17851E-13 | 2.22091E-16 |
| 9 | 8.294777 | -5.37153E-07 | 1.56844E-09 | 2.74623E-12 | -1.48515E-15 |
| 10 | -2.996045 | -4.25158E-08 | 1.14049E-09 | 2.92992E-12 | -9.31682E-16 |
| 11 | 0.361044 | -3.46948E-06 | 5.96141E-09 | -6.59211E-12 | 3.03604E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.117 |  | 0.000468 | printed | text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 1.46 | printed | Table 1.4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed. It is calculated from the printed magnification of
  0.117.
- The F-number 1.05 and the field angle of 40 degrees are printed for the first embodiment and taken
  for all four of its kind. The entrance pupil follows from the calculated focal length of 70.06 mm.
- The paraxial image lies 1.1 mm behind the phosphor. Rays further out, which carry most of the
  light, meet closer to it.
- The table was read by an AI from the text of the patent and traced before it was taken.
