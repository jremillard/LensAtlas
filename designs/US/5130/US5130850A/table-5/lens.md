# Projection television lens, 8 lenses, F/1.17, f = 158.212 mm

- lens: US5130850A/table-5
- source: US5130850A
- example: embodiment 5 (Table 5), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 158.212
- f_number: 1.17
- half_field_deg: 23.0
- magnification: -0.051
- wavelength_um: 0.543
- reading: AI

## Description

A lens for a projection television, by Mitsubishi Electric. It throws the picture of a small, very
bright picture tube onto a large screen; a set has three of them, for red, green and blue. Eight
lenses. The glass lenses carry most of the power; two weak plastic lenses with aspheric surfaces
correct the picture, so warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for green light (543 nm); the Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3300.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.434 | 20 | 1.59162 / 61.3 |  |
| 2 | 646.041 | 1.383 | air |  |
| 3 | 190.461 | 8.084 | 1.49425 / 55.4 | asphere |
| 4 | 227.923 | 27.875 | air | asphere |
| 5 | 1970.836 | 4.619 | 1.62442 / 36.3 |  |
| 6 | 155.864 | 37.904 | air |  |
| 7 | 113.496 | 30 | 1.59162 / 61.3 |  |
| 8 | -112.11 | 4.619 | 1.62443 / 36.3 |  |
| 9 | -1945.072 | 14.975 | air |  |
| 10 | 214.008 | 16.786 | 1.59162 / 61.3 |  |
| 11 | -1098.686 | 42.167 | air |  |
| 12 | -2011.495 | 8.263 | 1.49425 / 55.4 | asphere |
| 13 | -275.753 | 11 | air | asphere |
| 14 | -75 | 3.66 | 1.62443 / 36.3 |  |
| 15 | infinity | 14.5 | 1.40196 / 47.6 | cooling liquid |
| 16 | infinity | 14.5 | 1.5398 / 57.3 | tube glass |
| 17 | -550 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.483434 | 8.72496E-08 | 1.78884E-11 | 4.66804E-15 | -1.08017E-18 |
| 4 | 2.097083 | 2.02258E-07 | 2.82199E-11 | 6.69694E-15 | -1.36763E-18 |
| 12 | 11.814432 | -6.72432E-07 | -3.15628E-10 | 1.47672E-14 | -8.24551E-18 |
| 13 | -35.619087 | -7.64418E-07 | -3.52568E-10 | 4.08794E-14 | -8.29197E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 158.212 | mm | 1.46 | printed | embodiment 5 (Table 5) in text.md |
| magnification | magnification |  | -0.051 |  | 0.000204 | printed | embodiment 5 (Table 5) in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.05 | printed | embodiment 5 (Table 5) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is the one with a flat inside of the tube glass (158.214 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
