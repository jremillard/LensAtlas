# Projection lens for a television tube, 140.5 mm, F/1.1

- lens: US5212597A/embodiment-3
- source: US5212597A
- example: embodiment 3, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 140.5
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

- Object at a distance of 3351.2 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 226.97 | 9 | 1.49217 / 57.2 | asphere |
| 2 | 834 | 27.67 | air | asphere |
| 3 | -98.553 | 8 | 1.49217 / 57.2 | asphere |
| 4 | -123.93 | 17.68 | air | asphere |
| 5 | 395.14 | 30 | 1.61089 / 62.7 |  |
| 6 | -161.07 | 0.98 | air |  |
| 7 | -211.84 | 4.5 | 1.72692 / 28.9 |  |
| 8 | 923.43 | 15.17 | air |  |
| 9 | 100.21 | 42 | 1.61934 / 61.6 |  |
| 10 | -154.42 | 4.75 | 1.65552 / 32.4 |  |
| 11 | -438.6 | 24.67 | air |  |
| 12 | -398.6 | 7 | 1.49217 / 57.2 | asphere |
| 13 | -425.48 | 41.88 | air | asphere |
| 14 | -59.39 | 4.9 | 1.49217 / 57.2 | asphere |
| 15 | -1730.4 | 5.4 | air | asphere |
| 16 | infinity | 6.5 | 1.54212 | glass plate |
| 17 | infinity | 4.81 | 1.43000 | cooling liquid |
| 18 | infinity | 5.75 | 1.57125 | front plate of the tube |
| 19 | infinity | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.3340655E-07 | -2.9119908E-12 | -5.5114775E-16 | -2.1577888E-19 |
| 2 | 0 | 6.4596038E-09 | 7.1057074E-12 | -2.7987945E-16 | -8.9482018E-20 |
| 3 | 0 | 6.3927556E-07 | -7.3880579E-11 | 6.8221852E-15 | -1.8996932E-19 |
| 4 | 0 | 4.807935E-07 | -7.2752777E-11 | 6.3614033E-15 | -2.7790814E-19 |
| 12 | 0 | -6.762637E-07 | 3.808941E-11 | -9.4123237E-16 | -3.4484476E-20 |
| 13 | 0 | -4.068044E-07 | -1.287031E-11 | 3.5311983E-14 | -1.1520449E-17 |
| 14 | 0 | 1.2343037E-07 | -1.7756649E-10 | 9.3258252E-14 | -1.9751972E-17 |
| 15 | 0 | -3.0583151E-08 | -2.6169089E-11 | 4.5657601E-15 | 3.2707911E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 140.5 | mm | 0.84 | printed | embodiment 3 |
| magnification | magnification, image on the tube | object at the distance above | -0.044248 |  | 0.0002 | printed | embodiment 3, printed as 22.6 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Index: The text says that the refractive index is at the e line.
