# Projection lens for a television tube, 148.264 mm, F/1.1

- lens: US4767199A/embodiment-1
- source: US4767199A
- example: embodiment 1, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 148.264
- f_number: 1.1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for projection television, by Matsushita (Panasonic). It throws the picture of a bright
one-color tube on a screen, 10.5 times larger. A double Gauss lens of glass does most of the work.
An acrylic lens with aspheres makes it faster, and a negative lens at the tube flattens the field.
The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1657.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.31 | 14.22 | 1.67790 / 55.5 |  |
| 2 | 981.29 | 0.59 | air |  |
| 3 | 93.32 | 18.53 | 1.69350 / 53.3 |  |
| 4 | 259.13 | 0.59 | air |  |
| 5 | 275.33 | 3.54 | 1.54072 / 47.3 |  |
| 6 | 61.51 | 56.75 | air |  |
| 7 | -76.53 | 3.95 | 1.75520 / 27.7 |  |
| 8 | 4872.8 | 20.46 | 1.69350 / 53.3 |  |
| 9 | -98.26 | 0.28 | air |  |
| 10 | 291.93 | 18.39 | 1.69350 / 53.3 |  |
| 11 | -215.9 | 40.82 | air |  |
| 12 | 264.48 | 30.6 | 1.49178 / 57.7 | asphere |
| 13 | -172.05 | 44.1 | air | asphere |
| 14 | -80.05 | 3.95 | 1.49178 / 57.7 | asphere |
| 15 | infinity | 16.92 | 1.45 | cooling liquid |
| 16 | infinity | 11.62 | 1.50 | front plate of the tube |
| 17 | -2350 | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -2.4213 | -1.833E-08 | 8.328E-12 | -6.46E-16 | 1.536E-19 |
| 13 | 0.3146 | -3.321E-08 | 2.188E-12 | 1.849E-15 | -8.994E-20 |
| 14 | -0.3004 | -1.432E-07 | 3.929E-11 | 6.206E-16 | -2.109E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 148.264 | mm | 0.59 | printed | embodiment 1 |
| magnification | magnification, image on the tube | object at the distance above | -0.095238 |  | 0.0003 | printed | embodiment 1, printed as 10.5 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification.
- The equation of the patent has K where others have 1+K, so 1 is subtracted here.
- The best focus on the axis lies about 0.5 mm in front of the picture, more than usual.
- The table was read by an AI from the text of the patent and traced before it was taken.
