# Projection lens for a television tube, 143.8 mm, F/1.2

- lens: US4770513A/embodiment-4
- source: US4770513A
- example: embodiment 4, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 143.8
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

- Object at a distance of 1722.9 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.7 | 16.25 | 1.49311 / 57.6 | asphere |
| 2 | 2215.984 | 0.96 | air |  |
| 3 | 144.213 | 20.08 | 1.62287 / 60.3 |  |
| 4 | -400 | 5.74 | 1.62410 / 36.4 |  |
| 5 | 108.3 | 70.6 | air |  |
| 6 | 125.539 | 20.1 | 1.62287 / 60.3 |  |
| 7 | -93.688 | 5.7 | 1.62410 / 36.4 |  |
| 8 | -237.072 | 17.2 | air |  |
| 9 | 168.004 | 8.1 | 1.49311 / 57.6 |  |
| 10 | 114.702 | 40.2 | air | asphere |
| 11 | -70.222 | 6.7 | 1.49311 / 57.6 | asphere |
| 12 | infinity | 0 | air |  |
| 13 | infinity | 10.8 | 1.41000 | cooling liquid |
| 14 | infinity | 9.7 | 1.51872 | front plate of the tube |
| 15 | infinity | 0 | air | phosphor side of the tube |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -9.227E-08 | -1.847E-12 | -1.525E-15 | 8.643E-20 |
| 10 | 0 | 5.352E-07 | -3.344E-10 | 2.95E-13 | -6.651E-17 |
| 11 | -1 | 1.401E-07 | -3.942E-10 | 1.706E-13 | -9.423E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 143.8 | mm | 0.29 | printed | embodiment 4 |
| magnification | magnification, image on the tube | object at the distance above | -0.094607 |  | 0.0003 | printed | embodiment 4, printed as -10.57 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints K = 1 for a sphere and K = 0 for a parabola (surface 11). Here it is -1 for the
  parabola. The equation is a picture in the patent; the good focus confirms this reading.
- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification. Then the image lies on the back of the front plate within 0.02 mm, which confirms
  the table.
- The head of the last column of aspheres says r_17. It is r_11, the surface with the asterisk.
- The table was read by an AI from the text of the patent and traced before it was taken.
