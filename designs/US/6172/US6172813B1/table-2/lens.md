# Projection lens 18 mm for a rear projection screen with a reflective LCD

- lens: US6172813B1/table-2
- source: US6172813B1
- example: tables 1 to 3, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.1786
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens for large computer monitors and television sets with a reflective liquid crystal
imager, by Duke University and Compaq. A thin reflecting polarizer, tilted by 45 degrees between the
lens groups, separates the light for the imager from the light of the image. The object is the
liquid crystal imager, the image is on a screen of 529 mm diagonal.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.1 from surface 1, in a medium 1.50847 / 61.19.
- Stop: surface 18, diameter 16.
- Numerical aperture at the object 0.1786.
- Field: object heights up to 10.3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | air |  |
| 2 | infinity | 40 | 1.5168 / 64.17 |  |
| 3 | infinity | 1.5 | air |  |
| 4 | infinity | 2.5 | 1.78472 / 25.76 |  |
| 5 | 58.57127 | 8.8 | 1.58913 / 61.27 |  |
| 6 | -44.27827 | 0.5 | air |  |
| 7 | 102.6493 | 9.4 | 1.58913 / 61.27 |  |
| 8 | -34.32682 | 2.5 | 1.78472 / 25.76 |  |
| 9 | -101.7558 | 0.5 | air |  |
| 10 | 45.26133 | 5.1 | 1.5168 / 64.17 |  |
| 11 | 142.304 | 17.704 | air |  |
| 12 | infinity | 0 | air | plane, tilted 45 degrees in the patent |
| 13 | infinity | 0.7 | 1.5168 / 64.17 | reflecting polarizer, tilted 45 degrees in the patent |
| 14 | infinity | 0.125 | 1.58 / 58 | reflecting polarizer, tilted 45 degrees in the patent |
| 15 | infinity | 0.7 | 1.5168 / 64.17 | reflecting polarizer, tilted 45 degrees in the patent |
| 16 | infinity | 0 | air |  |
| 17 | infinity | 12.596 | air | plane, tilted back |
| 18 | infinity | 0 | air | aperture stop |
| 19 | 27.40444 | 4 | 1.66446 / 35.83 |  |
| 20 | infinity | 0.125 | 1.45 / 58 |  |
| 21 | infinity | 2.65 | 1.66446 / 35.83 |  |
| 22 | 51.24619 | 19.2 | air |  |
| 23 | 30.24837 | 4.5 | 1.4917 / 57.44 | asphere |
| 24 | 33.3 | 10.5 | air |  |
| 25 | -14.45517 | 6.8 | 1.5168 / 64.17 |  |
| 26 | -35.82717 | 1.55 | air |  |
| 27 | -26.2 | 4.3 | 1.4917 / 57.44 | asphere |
| 28 | -66 | 447 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0.4194 | -1.28E-05 | -2.83E-08 | 4.1E-11 | -5E-14 |
| 27 | -1.5309 | 4.67E-06 | 1.77E-08 | -4.57E-12 | -2.92E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.15 | printed | Table 1 in text.md |

## Printed but not compared

- Magnification 26.25 for the screen at 447 mm. The paraxial value at this distance is about 26.1.
- Exit pupil diameter 6.5 mm, 473 mm in front of the image.
- Diameters of the surfaces in Table 2.

## Notes

- The plates S13 to S16 of the reflecting polarizer are tilted by 45 degrees in the patent and the
  parts behind them are shifted sideways by 0.533 mm to make up for it. Here everything is centered
  on one axis.
- Glass: the patent only names BK7, SF11, SK5, BASF2, ZKN7 and acrylic. The indices are the usual
  ones of the Schott catalog, and 1.4917 for acrylic.
- The paraxial image lies 510 mm behind the last surface, the screen at 447 mm. The lens has a lot
  of spherical aberration: rays at the full aperture cross the axis at 442 mm.
- The illumination lens of Table 5 is not included.
- The table was read by an AI from the text of the patent and traced before it was taken.
