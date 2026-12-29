# Projection lens for a television tube, 100 mm, F/1.2

- lens: US4682861A/embodiment-5
- source: US4682861A
- example: embodiment 5, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100.0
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

- Object at a distance of 882.55 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.47 | 9.76 | 1.49375 / 57.4 | asphere |
| 2 | 599.41 | 59.89 | air |  |
| 3 | -30105.01 | 19.61 | 1.60542 / 60.7 |  |
| 4 | -103.24 | 0.15 | air |  |
| 5 | 73.72 | 26.18 | 1.49375 / 57.4 |  |
| 6 | 106.11 | 51.29 | air | asphere |
| 7 | -55.75 | 5.02 | 1.51825 / 64.1 |  |
| 8 | infinity | 0.2 | air |  |
| 9 | infinity | 6.12 | 1.44200 / 55.6 | cooling liquid |
| 10 | infinity | 10.94 | 1.54212 / 59.5 | front plate of the tube |
| 11 | 5017.5 | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.12E-04 | 0 | -2.3E-07 | 0 | -6.19E-11 | 0 | 3.24E-15 | 0 | -2.69E-18 |
| 6 | 0 | 0 | -7.39E-07 | 5.61E-07 | -1.94E-11 | -3.94E-10 | -1.31E-12 | 2.27E-13 | -1.18E-16 | -5.45E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 1.2 | printed | embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficients A to E belong to r to the power 2, 4, 6, 8 and 10, and A' to D' to 3, 5, 7 and 9.
  The equation is a picture in the patent. With this order the printed focal length and a sharp
  image come out.
- Object: the distance of the screen is not printed. It is chosen so that the paraxial image lies on
  the last surface, where the phosphor of the tube is.
- The focal length comes out 0.6 % longer than the printed 100. The table is a scaled one, with
  rounded numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
