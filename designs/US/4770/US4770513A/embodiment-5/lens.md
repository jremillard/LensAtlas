# Projection lens for a television tube, 143.7 mm, F/1.2

- lens: US4770513A/embodiment-5
- source: US4770513A
- example: embodiment 5, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 143.7
- f_number: 1.2
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for projection television, by Nikon (Nippon Kogaku). It throws the picture of a bright
one-color tube on a screen. Three aspheric plastic lenses do the correcting, and most of the power
is in a glass lens, so that warmth changes the focus little. A cooling liquid fills the space
between the last lens and the tube. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1720.4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.095 | 20 | 1.62287 / 60.3 |  |
| 2 | 797.471 | 0.9 | air |  |
| 3 | 167.032 | 16 | 1.49311 / 57.6 | asphere |
| 4 | infinity | 6 | 1.58975 / 30.3 |  |
| 5 | 110.177 | 71 | air |  |
| 6 | 121.636 | 22 | 1.62287 / 60.3 |  |
| 7 | -93.688 | 5 | 1.62410 / 36.4 |  |
| 8 | -280.383 | 17 | air |  |
| 9 | 132.241 | 8 | 1.49311 / 57.6 |  |
| 10 | 109.869 | 40.1 | air | asphere |
| 11 | -67.597 | 7 | 1.49311 / 57.6 | asphere |
| 12 | infinity | 0 | air |  |
| 13 | infinity | 9 | 1.41000 | cooling liquid |
| 14 | infinity | 11.3 | 1.51872 | front plate of the tube |
| 15 | infinity | 0 | air | phosphor side of the tube |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.274E-07 | -6.692E-12 | -6.573E-16 | 5.935E-20 |
| 10 | 0 | 3.193E-07 | -1.445E-10 | 8.974E-14 | -2.059E-17 |
| 11 | -1 | -4.082E-09 | -5.188E-10 | 2.504E-13 | -5.752E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 143.7 | mm | 0.29 | printed | embodiment 5 |
| magnification | magnification, image on the tube | object at the distance above | -0.094607 |  | 0.0003 | printed | embodiment 5, printed as -10.57 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints K = 1 for a sphere and K = 0 for a parabola (surface 11). Here it is -1 for the
  parabola. The equation is a picture in the patent; the good focus confirms this reading.
- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification. Then the image lies on the back of the front plate within 0.02 mm, which confirms
  the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
