# Projection lens for a television tube, 108.5 mm, F/1.1

- lens: US5493446A/embodiment-3
- source: US5493446A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 108.5
- f_number: 1.1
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

- Object at a distance of 1429.93 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.083 | 16 | 1.59142 / 61.0 |  |
| 2 | 84.494 | 5.5 | air |  |
| 3 | 113.923 | 6.5 | 1.73432 / 28.1 |  |
| 4 | 77.172 | 10.5 | air |  |
| 5 | 79 | 8 | 1.49416 / 57.2 | asphere |
| 6 | 103 | 35.3 | air | asphere |
| 7 | 83.204 | 32 | 1.62286 / 60.1 |  |
| 8 | -68.099 | 5 | 1.79180 / 25.9 |  |
| 9 | -123.717 | 12.9 | air |  |
| 10 | 1617.389 | 8 | 1.49416 / 57.2 | asphere |
| 11 | 5217.297 | 42 | air | asphere |
| 12 | -45.715 | 7 | 1.53800 / 58.2 | asphere |
| 13 | -54.5 | 5 | 1.43978 / 57.4 | cooling liquid (ethylene glycol) |
| 14 | infinity | 10.3 | 1.54036 / 59.5 | front plate of the tube |
| 15 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0.5 | -6.7143E-07 | -1.5121E-10 | -6.8647E-14 | 1.8E-17 | 0 |
| 6 | 0 | 1.2314E-07 | -8.0391E-11 | 1.8875E-14 | 8.0434E-18 | 0 |
| 10 | -2.5 | 7.3671E-07 | 2.563E-10 | -1.1477E-13 | -1.4E-17 | 0 |
| 11 | 1 | 1.2686E-06 | 9.0796E-11 | 7.3043E-14 | -7.1685E-18 | -1.93E-20 |
| 12 | 0.05 | -7.1739E-07 | 9.0143E-10 | -4.8903E-19 | 1.5777E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 108.5 | mm | 0.22 | printed | Embodiment 3 |
| magnification | magnification, image on the tube | object at the distance above | -0.083333 |  | 0.0002 | printed | Embodiment 3, printed as -12 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- Surface 5: the patent prints A6 = 1.5121E-10 (also on the page of the PDF). With the minus sign,
  as in the next lens of the patent, the path difference on the axis falls from about 1,000 to 9
  wavelengths, so the sign is a misprint.
- Surface 11: the patent prints "A2 = 10". Every other surface has A2 = 0, and any other value would
  give a wrong focal length, so it is read as 0.
- The patent uses K = 1 for a sphere; here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
