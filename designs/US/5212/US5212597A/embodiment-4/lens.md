# Projection lens for a television tube, 141.3 mm, F/1.1

- lens: US5212597A/embodiment-4
- source: US5212597A
- example: embodiment 4, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 141.3
- f_number: 1.1
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a video projector with cathode ray tubes, by Fuji. It throws the picture of a bright
one-color tube on a large screen, more than 22 times larger. Four aspheric plastic lenses do the
correcting, glass lenses with a cemented pair do the work. Two plates with cooling liquid between
them stand in front of the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3345.7 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 464.02 | 12 | 1.49217 / 57.2 | asphere |
| 2 | 1036.95 | 28.63 | air | asphere |
| 3 | -99.388 | 9 | 1.49217 / 57.2 | asphere |
| 4 | -101.774 | 24.25 | air | asphere |
| 5 | 164.174 | 30.02 | 1.61399 / 62.5 |  |
| 6 | -200.14 | 4.5 | 1.84841 / 25.9 |  |
| 7 | -2237.24 | 0.98 | air |  |
| 8 | 201.83 | 4.75 | 1.61270 / 34.5 |  |
| 9 | 111.49 | 0.98 | air |  |
| 10 | 103.12 | 35 | 1.64556 / 56.4 |  |
| 11 | -600.28 | 50.06 | air |  |
| 12 | -445.45 | 8 | 1.49217 / 57.2 | asphere |
| 13 | -290.69 | 25.74 | air | asphere |
| 14 | -65.582 | 4.9 | 1.49217 / 57.2 | asphere |
| 15 | 930.53 | 5.4 | air | asphere |
| 16 | infinity | 6.5 | 1.54212 | glass plate |
| 17 | infinity | 4.81 | 1.43000 | cooling liquid |
| 18 | infinity | 5.75 | 1.57125 | front plate of the tube |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.388379E-07 | -1.4934589E-11 | -3.4017095E-16 | -1.5157502E-19 |
| 2 | 0 | -1.8252131E-10 | 1.3048477E-11 | -7.9512398E-16 | -1.5102665E-19 |
| 3 | 0 | 7.292617E-07 | -7.1952844E-11 | 6.5703992E-15 | -2.3831746E-19 |
| 4 | 0 | 4.7976189E-07 | -7.7347947E-11 | 6.2969385E-15 | -3.0835876E-19 |
| 12 | 0 | -7.3751856E-07 | 3.6380528E-11 | -1.1923846E-15 | -4.3385064E-20 |
| 13 | 0 | -4.1432901E-07 | -1.2070956E-11 | 3.5537837E-14 | -1.151537E-17 |
| 14 | 0 | 1.3033266E-07 | -1.7801316E-10 | 9.3210856E-14 | -1.9754168E-17 |
| 15 | 0 | -1.2150742E-07 | -2.8274213E-11 | 4.7945056E-15 | 3.3695125E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 141.3 | mm | 0.85 | printed | embodiment 4 |
| magnification | magnification, image on the tube | object at the distance above | -0.044643 |  | 0.0002 | printed | embodiment 4, printed as 22.4 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: The text says that the refractive index is at the e line.
