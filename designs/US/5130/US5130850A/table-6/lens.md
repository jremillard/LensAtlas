# Projection television lens, 8 lenses, F/1.17, f = 154.085 mm

- lens: US5130850A/table-6
- source: US5130850A
- example: embodiment 6 (Table 6), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 154.085
- f_number: 1.17
- half_field_deg: 23.0
- magnification: -0.0502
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

- Object at a distance of 3251.3 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.916 | 20 | 1.59162 / 61.3 |  |
| 2 | 1044.694 | 1.383 | air |  |
| 3 | 169.709 | 8.084 | 1.49425 / 55.4 | asphere |
| 4 | 195.844 | 27.875 | air | asphere |
| 5 | 4162.71 | 4.619 | 1.62442 / 36.3 |  |
| 6 | 160.444 | 37.437 | air |  |
| 7 | 111.953 | 30 | 1.59162 / 61.3 |  |
| 8 | -108.288 | 4.619 | 1.62443 / 36.3 |  |
| 9 | -2172.475 | 15.243 | air |  |
| 10 | 224.015 | 18.384 | 1.59162 / 61.3 |  |
| 11 | -545.033 | 40.75 | air |  |
| 12 | 15810.384 | 8.263 | 1.49425 / 55.4 | asphere |
| 13 | -334.607 | 11 | air | asphere |
| 14 | -75 | 3.8 | 1.62443 / 36.3 |  |
| 15 | infinity | 14.1 | 1.40196 / 47.6 | cooling liquid |
| 16 | infinity | 14.5 | 1.5398 / 57.3 | tube glass |
| 17 | -550 | 0 | air | inside of the tube, with the phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 2.102844 | 5.95756E-08 | 2.30942E-11 | 4.93011E-15 | -1.27769E-18 |
| 4 | 1.558791 | 1.74913E-07 | 4.03681E-11 | 5.84889E-15 | -1.37594E-18 |
| 12 | -49.96591 | -9.83916E-07 | -1.66624E-10 | -2.74082E-14 | -9.62109E-18 |
| 13 | -41.281257 | -9.45896E-07 | -2.33153E-10 | 1.25368E-14 | -9.48563E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 154.085 | mm | 1.35 | printed | embodiment 6 (Table 6) in text.md |
| magnification | magnification |  | -0.0502 |  | 0.000201 | printed | embodiment 6 (Table 6) in text.md |
| bf | paraxial image, from the phosphor (last surface) |  | 0 | mm | 0.07 | printed | embodiment 6 (Table 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length is the one with a flat inside of the tube glass (154.088 mm calculated).
- The distance of the screen is not printed. It is calculated from the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
