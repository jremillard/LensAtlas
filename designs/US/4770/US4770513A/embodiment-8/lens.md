# Projection lens for a television tube, 126.9 mm, F/1.08

- lens: US4770513A/embodiment-8
- source: US4770513A
- example: embodiment 8, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 126.9
- f_number: 1.08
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

- Object at a distance of 1430.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.921 | 24 | 1.62287 / 60.3 |  |
| 2 | 1108.16 | 0.2 | air |  |
| 3 | 135.649 | 15 | 1.49311 / 57.6 | asphere |
| 4 | -1474.68 | 4 | 1.59628 / 31.0 |  |
| 5 | 108.117 | 54 | air |  |
| 6 | 139.705 | 26 | 1.62287 / 60.3 |  |
| 7 | -113.316 | 4.5 | 1.65285 / 33.8 |  |
| 8 | -258.459 | 6 | air |  |
| 9 | 229.964 | 7 | 1.49311 / 57.6 |  |
| 10 | 299.996 | 33 | air | asphere |
| 11 | -55.364 | 6 | 1.49311 / 57.6 | asphere |
| 12 | infinity | 0 | air |  |
| 13 | infinity | 5.8 | 1.41000 | cooling liquid |
| 14 | infinity | 15 | 1.51872 | front plate of the tube |
| 15 | -2350 | 0 | air |  |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.91619E-07 | -6.66213E-12 | -7.09157E-15 | 1.02134E-18 |
| 10 | 0 | 2.3315E-07 | -3.25427E-10 | 1.47427E-13 | -3.56388E-17 |
| 11 | -1 | -7.07972E-07 | -8.67162E-11 | 9.00252E-14 | -2.49813E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 126.9 | mm | 0.25 | printed | embodiment 8 |
| magnification | magnification, image on the tube | object at the distance above | -0.102041 |  | 0.0003 | printed | embodiment 8, printed as -9.8 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints K = 1 for a sphere and K = 0 for a parabola (surface 11). Here it is -1 for the
  parabola. The equation is a picture in the patent; the good focus confirms this reading.
- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification. Then the image lies on the back of the front plate within 0.02 mm, which confirms
  the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
