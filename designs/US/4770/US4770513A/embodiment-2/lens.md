# Projection lens for a television tube, 149.4 mm, F/1.2

- lens: US4770513A/embodiment-2
- source: US4770513A
- example: embodiment 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 149.4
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
- Refractive index is at the e line (546.1 nm). The Abbe numbers are not printed in this table.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1802.3 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.614 | 17.5 | 1.49311 | asphere |
| 2 | 1238.391 | 100 | air |  |
| 3 | 139.32 | 24 | 1.62287 |  |
| 4 | -139.32 | 6 | 1.62410 |  |
| 5 | -331.819 | 22.3 | air |  |
| 6 | 116.134 | 9 | 1.49311 |  |
| 7 | 102.423 | 44 | air | asphere |
| 8 | -64.983 | 7 | 1.49311 | asphere |
| 9 | infinity | 0 | air |  |
| 10 | infinity | 15 | 1.41000 | cooling liquid |
| 11 | infinity | 7.1 | 1.51872 | front plate of the tube |
| 12 | infinity | 0 | air | phosphor side of the tube |

Materials are index / Abbe number; a number alone is the index.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.915E-08 | -9.904E-12 | 1.74E-15 | -2E-19 |
| 7 | 0 | 2.645E-07 | -1.476E-10 | 7.985E-14 | -1.731E-17 |
| 8 | -1 | 3.326E-07 | -7.211E-10 | 2.712E-13 | -4.693E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 149.4 | mm | 0.3 | printed | embodiment 2 |
| magnification | magnification, image on the tube | object at the distance above | -0.093897 |  | 0.0003 | printed | embodiment 2, printed as -10.65 towards the screen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints K = 1 for a sphere and K = 0 for a parabola (surface 8). Here it is -1 for the
  parabola. The equation is a picture in the patent; the good focus confirms this reading.
- Object: the distance of the screen is not printed. It is calculated from the printed
  magnification. Then the image lies on the back of the front plate within 0.02 mm, which confirms
  the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
