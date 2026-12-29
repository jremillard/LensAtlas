# Projection lens for a television tube, 171 mm, F/1.24

- lens: US5493446A/embodiment-2
- source: US5493446A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 171.0
- f_number: 1.24
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a video projector with cathode ray tubes, by Nikon. It throws the picture of a bright
one-color tube on a large screen. Two aspheric plastic lenses do the correcting, glass lenses with a
cemented pair do the work. A cooling liquid stands between the last lens and the tube. The table
runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3155.67 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.3024 | 20 | 1.591420 / 61.2 |  |
| 2 | 183.8506 | 8 | air |  |
| 3 | 166.3703 | 8 | 1.704440 / 30.1 |  |
| 4 | 98.9127 | 14 | air |  |
| 5 | 110.1799 | 10 | 1.49416 / 57.2 | asphere |
| 6 | 141.3717 | 66 | air | asphere |
| 7 | 122.4549 | 41 | 1.591420 / 61.2 |  |
| 8 | -104.65 | 6 | 1.734320 / 28.3 |  |
| 9 | -187.0275 | 25 | air |  |
| 10 | 900 | 9 | 1.49416 / 57.2 | asphere |
| 11 | 880 | 58 | air | asphere |
| 12 | -80.551 | 7 | 1.624090 / 36.3 |  |
| 13 | infinity | 21 | 1.415280 / 56.3 | cooling liquid (ethylene glycol) |
| 14 | infinity | 7 | 1.536040 / 51.6 | front plate of the tube |
| 15 | infinity | 0 | air | phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.3531E-07 | -2.4488E-12 | -1.2515E-14 | 9E-19 |
| 6 | 0 | 2.1085E-08 | 5.7437E-12 | -1.1273E-14 | 1E-18 |
| 10 | 0 | 4.8046E-07 | -7.5855E-12 | -1.0961E-14 | -7.25E-19 |
| 11 | 0 | 6.9177E-07 | 1.0248E-11 | -6.514E-15 | -2.6E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 171 | mm | 0.34 | printed | Embodiment 2 |
| magnification | magnification, image on the tube | object at the distance above | -0.05848 |  | 0.0002 | printed | Embodiment 2, printed as 17.1 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- The patent uses K = 1 for a sphere; here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
