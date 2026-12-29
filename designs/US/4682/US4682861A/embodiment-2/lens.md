# Projection lens for a television tube, 103.09 mm, F/1.2

- lens: US4682861A/embodiment-2
- source: US4682861A
- example: embodiment 2, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 103.09
- f_number: 1.2
- wavelength_um: 0.5461
- reading: AI

## Description

A very fast wide-angle lens for projection television, by Canon. It throws the picture of a bright
one-color tube on a screen. Lenses 1 and 3 are of plastic, 2 and 4 of glass. The last lens stands
against the cooling liquid and the front plate of the tube. The table runs from the screen to the
tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1056 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.291 | 10.02 | 1.49375 / 57.4 | asphere |
| 2 | 551.418 | 42.75 | air |  |
| 3 | 347.059 | 29.76 | 1.60548 / 60.7 |  |
| 4 | -104.888 | 10.21 | air |  |
| 5 | 142.523 | 22.04 | 1.49375 / 57.4 |  |
| 6 | 290.336 | 49.17 | air | asphere |
| 7 | -57.8 | 5 | 1.51825 / 64.1 |  |
| 8 | infinity | 2 | air |  |
| 9 | infinity | 6.1 | 1.44200 / 55.8 | cooling liquid |
| 10 | infinity | 10.9 | 1.54212 / 59.5 | front plate of the tube |
| 11 | 5000 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.275E-04 | 0 | -3.371E-07 | 0 | -1.12E-10 | 0 | 2.48E-15 | 0 | -2.861E-18 |
| 6 | 0 | 0 | 4.181E-06 | 3.755E-07 | -2.16E-09 | -4.283E-10 | -1.589E-12 | 2.401E-13 | 3.542E-17 | -4.216E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103.09 | mm | 1.24 | printed | embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients A to E belong to r to the power 2, 4, 6, 8 and 10, and A' to D' to 3, 5, 7 and 9.
  The equation is a picture in the patent. With this order the printed focal length and a sharp
  image come out.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length agrees with the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
