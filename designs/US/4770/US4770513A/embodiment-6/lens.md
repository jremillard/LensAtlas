# Projection lens for a television tube, 138 mm, F/1.16

- lens: US4770513A/embodiment-6
- source: US4770513A
- example: embodiment 6, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 138.0
- f_number: 1.16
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

- Object at a distance of 4349.4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.347 | 17 | 1.51872 / 64.1 |  |
| 2 | 1522.971 | 0.8 | air |  |
| 3 | 118.817 | 17.4 | 1.49311 / 57.6 | asphere |
| 4 | infinity | 5.4 | 1.58975 / 30.3 |  |
| 5 | 129.631 | 64.7 | air |  |
| 6 | 119.22 | 24 | 1.62287 / 60.3 |  |
| 7 | -80 | 4.5 | 1.70444 / 30.1 |  |
| 8 | -148.507 | 5.8 | air |  |
| 9 | 125.766 | 5.6 | 1.49311 / 64.1 |  |
| 10 | 98.443 | 34.4 | air | asphere |
| 11 | -46.449 | 6 | 1.49311 / 64.1 | asphere |
| 12 | infinity | 4.4 | air |  |
| 13 | infinity | 16 | 1.51872 | front plate of the tube |
| 14 | infinity | 0 | air | phosphor side of the tube |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.066E-07 | -2.368E-11 | 2.1E-15 | -8.124E-19 |
| 10 | 0 | 3.883E-07 | -1.374E-10 | 8.384E-14 | -1.449E-17 |
| 11 | -1 | 1.188E-06 | -2.196E-10 | 1.082E-13 | -2.688E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 138 | mm | 0.28 | printed | embodiment 6 |
| magnification | magnification, image on the tube | object at the distance above | -0.033333 |  | 0.0003 | printed | embodiment 6, printed as -30 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints K = 1 for a sphere and K = 0 for a parabola (surface 11). Here it is -1 for the
  parabola. The equation is a picture in the patent; the good focus confirms this reading.
- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification. Then the image lies on the back of the front plate within 0.02 mm, which confirms
  the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
