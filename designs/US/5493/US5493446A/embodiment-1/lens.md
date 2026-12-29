# Projection lens for a television tube, 171.5 mm, F/1.24

- lens: US5493446A/embodiment-1
- source: US5493446A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 171.5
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

- Object at a distance of 3165.38 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.623 | 20 | 1.591430 / 61.19 |  |
| 2 | 174.644 | 11 | air |  |
| 3 | 159.145 | 8 | 1.734317 / 28.3 |  |
| 4 | 101.559 | 11 | air |  |
| 5 | 110.48 | 10 | 1.494160 / 57.2 | asphere |
| 6 | 139.7 | 66 | air | asphere |
| 7 | 122.327 | 41 | 1.591430 / 61.1 |  |
| 8 | -103.478 | 6 | 1.734317 / 28.3 |  |
| 9 | -184.645 | 25 | air |  |
| 10 | 1250 | 9 | 1.494160 / 57.2 | asphere |
| 11 | 1190 | 57.9943 | air | asphere |
| 12 | -80.551 | 7 | 1.624090 / 36.3 |  |
| 13 | infinity | 21 | 1.415280 / 56.3 | cooling liquid (ethylene glycol) |
| 14 | infinity | 7 | 1.536040 / 51.6 | front plate of the tube |
| 15 | infinity | 0 | air | phosphor |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.08E-07 | 9.1364E-12 | -1.271E-14 | 7.9E-19 |
| 6 | 0 | 5.9277E-08 | 1.8607E-11 | -1.1206E-14 | 8.99999E-19 |
| 10 | 0 | 5.0251E-07 | 3.9743E-12 | -1.2944E-14 | -6.6E-19 |
| 11 | 3 | 7.0825E-07 | 2.2425E-11 | -7.9135E-15 | -2.6E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 171.5 | mm | 0.34 | printed | Embodiment 1 |
| magnification | magnification, image on the tube | object at the distance above | -0.05848 |  | 0.0002 | printed | Embodiment 1, printed as 17.1 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- With the printed numbers the outer rays on the axis miss the focus by up to 3 mm. A smaller A6 of
  surface 11 would bring them together, so one of the aspheric numbers is probably misprinted. It
  could not be proven which, so all are kept as printed.
- The patent uses K = 1 for a sphere; here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
