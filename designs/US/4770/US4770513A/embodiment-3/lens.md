# Projection lens for a television tube, 152.5 mm, F/1.03

- lens: US4770513A/embodiment-3
- source: US4770513A
- example: embodiment 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 152.5
- f_number: 1.03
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

- Object at a distance of 1425.3 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 174.189 | 20 | 1.49397 | asphere |
| 2 | -52099.519 | 134 | air |  |
| 3 | 111.11 | 33 | 1.62041 |  |
| 4 | -639.783 | 12.3 | air |  |
| 5 | 102.602 | 9 | 1.49397 |  |
| 6 | 89.16 | 50.4 | air | asphere |
| 7 | -74.937 | 7.4 | 1.49397 | asphere |
| 8 | infinity | 0 | air |  |
| 9 | infinity | 12 | 1.41000 | cooling liquid |
| 10 | infinity | 7 | 1.51953 | front plate of the tube |
| 11 | infinity | 0 | air | phosphor side of the tube |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.04E-08 | -7.559E-12 | 1.262E-15 | -9.822E-20 |
| 6 | 0 | 1.683E-07 | 6.758E-11 | -2.936E-14 | 8.893E-18 |
| 7 | -1 | -8.489E-07 | 1.625E-10 | -6.551E-15 | -8.379E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 152.5 | mm | 0.3 | printed | embodiment 3 |
| magnification | magnification, image on the tube | object at the distance above | -0.121655 |  | 0.0003 | printed | embodiment 3, printed as -8.22 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints K = 1 for a sphere and K = 0 for a parabola (surface 7). Here it is -1 for the
  parabola. The equation is a picture in the patent; the good focus confirms this reading.
- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification. Then the image lies on the back of the front plate within 0.02 mm, which confirms
  the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
