# Projection lens for a television tube, 106.5 mm, F/1.1

- lens: US4770513A/embodiment-1
- source: US4770513A
- example: embodiment 1, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 106.5
- f_number: 1.1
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
- Refractive index is at the e line (546.1 nm). The Abbe numbers are not printed in this table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1003.6 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.818 | 13 | 1.49397 | asphere |
| 2 | 707.141 | 58 | air |  |
| 3 | 116.671 | 20 | 1.62041 |  |
| 4 | -166.3 | 23 | air |  |
| 5 | 231.147 | 6.5 | 1.49397 |  |
| 6 | 164.907 | 30.37 | air | asphere |
| 7 | -47.143 | 5 | 1.49397 | asphere |
| 8 | infinity | 0 | air |  |
| 9 | infinity | 16 | 1.41000 | cooling liquid |
| 10 | infinity | 7 | 1.51953 | front plate of the tube |
| 11 | infinity | 0 | air | phosphor side of the tube |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.232E-07 | -8.053E-11 | 2.548E-14 | -6.589E-18 |
| 6 | 0 | 6.576E-07 | -1.742E-10 | 7.448E-14 | 3.381E-18 |
| 7 | -1 | -1.91E-07 | -8.626E-10 | 2.777E-13 | -6.437E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 106.5 | mm | 0.21 | printed | embodiment 1 |
| magnification | magnification, image on the tube | object at the distance above | -0.125786 |  | 0.0003 | printed | embodiment 1, printed as -7.95 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints K = 1 for a sphere and K = 0 for a parabola (surface 7). Here it is -1 for the
  parabola. The equation is a picture in the patent; the good focus confirms this reading.
- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification. Then the image lies on the back of the front plate within 0.02 mm, which confirms
  the table.
- The table prints an aperture ratio of 1:10. That must be a misprint of 1:1.10: with F/1.1 the
  light on the axis still meets well, with F/1.0 the outermost light misses the picture by several
  mm, and the other lenses of the patent have F/1.03 to F/1.2.
- The table was read by an AI from the text of the patent and traced before it was taken.
