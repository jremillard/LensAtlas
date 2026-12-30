# Infrared zoom relay telescope, 6 elements, 168.5 to 811.8 mm

- lens: US3825315A/table-2a
- source: US3825315A
- example: Tables 2A and 2B
- type: infrared telescope
- elements: 6
- surfaces: sphere, conic
- materials: constant index
- configurations: 5
- object: infinity
- focal_length_mm: 168.5 to 811.8
- wavelength_um: 10
- reading: AI

## Description

A zoom lens for the heat radiation of 8 to 14 micrometers. The three front lenses form a first
picture, and three moving lenses throw it on the detector. The stop behind them, where a scanning
mirror turns, is imaged onto the front lens at every focal length, so the front lens stays as small
as possible.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is the printed one for 8 to 14 µm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives all lengths in inches. They are multiplied by 25.4 here.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d8 | d10 | d12 | bf |
|---|---|---|---|---|---|---|
| 1 | 168.529 | 149.6314 | 102.3112 | 14.1986 | 43.2308 | 172.1561 |
| 2 | 252.6538 | 112.9792 | 93.8276 | 27.3304 | 75.2094 | 172.2072 |
| 3 | 366.1156 | 81.5086 | 91.059 | 31.3436 | 105.4862 | 172.4667 |
| 4 | 560.1208 | 54.7624 | 91.3384 | 17.6022 | 145.6944 | 173.3063 |
| 5 | 811.784 | 26.4668 | 102.362 | 17.018 | 163.5252 | 172.9984 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 548.902433 | 8.580653 | 4.003 | element 1, germanium, asphere |
| 2 | 1267.095789 | 186.483041 | air |  |
| 3 | 85.977095 | 4.411015 | 2.407 | element 2, zinc selenide |
| 4 | 73.771684 | 149.844582 | air |  |
| 5 | 162.943642 | 9.385097 | 4.003 | element 3, germanium |
| 6 | 274.099249 | d6 | air |  |
| 7 | -38.703682 | 2.802814 | 2.407 | element 4, zinc selenide |
| 8 | -69.892697 | d8 | air |  |
| 9 | -288.088426 | 7.48919 | 4.003 | element 5, germanium |
| 10 | -184.754139 | d10 | air |  |
| 11 | 277.067924 | 7.586447 | 4.003 | element 6, germanium, asphere |
| 12 | 494.075644 | d12 | air |  |
| 13 | infinity | bf | air | stop |

Materials are indexes in the infrared: 4.003 for germanium, 2.407 for zinc selenide.

| surface | K |
|---|---|
| 1 | -1 |
| 11 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 168.529 | mm | 0.674116 | printed | table 2B |
| f_2 | focal length | position 2 | 252.6538 | mm | 1.0106152 | printed | table 2B |
| f_3 | focal length | position 3 | 366.1156 | mm | 1.4644624 | printed | table 2B |
| f_4 | focal length | position 4 | 560.1208 | mm | 2.2404832 | printed | table 2B |
| f_5 | focal length | position 5 | 811.784 | mm | 3.247136 | printed | table 2B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is a picture between the third and the fourth lens, so the final picture is upright and the
  traced focal length is negative. The table gives its size.
- The printed distance from the stop to the picture is 6.803485 inches. The paraxial image comes out
  0.1 to 0.4 % away from it and is used here.
- The parabolic surfaces are surfaces 1 and 11 (K = -1).
- The picture surface is curved, with a radius of -8.2 inches.
- Aperture: the text gives f/5 for the first lens and nothing for this one.
- The table was read by an AI from the text of the patent and traced before it was taken.
