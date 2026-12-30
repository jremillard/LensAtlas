# Infrared zoom relay telescope, 6 elements, 203.2 to 1016 mm, f/5

- lens: US3825315A/table-1a
- source: US3825315A
- example: Tables 1A and 1B
- type: infrared telescope
- elements: 6
- surfaces: sphere, conic
- materials: constant index
- configurations: 7
- object: infinity
- focal_length_mm: 203.2 to 1016
- f_number: 5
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
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d8 | d12 | bf |
|---|---|---|---|---|---|---|
| 1 | 1016 | 5 | 61.2648 | 97.0026 | 158.2674 | 174.1395 |
| 2 | 777.24 | 5 | 79.4004 | 89.9922 | 147.1676 | 173.8026 |
| 3 | 591.82 | 5 | 99.2886 | 86.1822 | 131.0894 | 173.5912 |
| 4 | 454.3806 | 5 | 120.2944 | 85.0392 | 111.2266 | 173.3671 |
| 5 | 345.44 | 5 | 141.4272 | 86.4108 | 88.7222 | 173.1154 |
| 6 | 264.16 | 5 | 161.3916 | 90.4494 | 64.7192 | 172.9214 |
| 7 | 203.2 | 5 | 178.4858 | 97.79 | 40.2844 | 172.6218 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 629.1326 | 13.2842 | 4.003 | element 1, germanium, asphere |
| 2 | 1428.5976 | 218.8972 | air |  |
| 3 | 152.4254 | 5.0546 | 4.003 | element 2, germanium |
| 4 | 126.238 | 198.2724 | air |  |
| 5 | 182.1688 | 6.2738 | 4.003 | element 3, germanium |
| 6 | 329.1586 | d6 | air |  |
| 7 | -40.3352 | 2.794 | 2.407 | element 4, zinc selenide |
| 8 | -87.2236 | d8 | air |  |
| 9 | -351.3074 | 7.4676 | 4.003 | element 5, germanium |
| 10 | -182.0926 | 0.5842 | air |  |
| 11 | 251.7902 | 7.6454 | 4.003 | element 6, germanium, asphere |
| 12 | 342.1634 | d12 | air |  |
| 13 | infinity | bf | air | stop |

Materials are indexes in the infrared: 4.003 for germanium, 2.407 for zinc selenide.

| surface | K |
|---|---|
| 1 | -1 |
| 11 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1016 | mm | 7.62 | printed | table 1B |
| f_2 | focal length | position 2 | 777.24 | mm | 5.8293 | printed | table 1B |
| f_3 | focal length | position 3 | 591.82 | mm | 4.43865 | printed | table 1B |
| f_4 | focal length | position 4 | 454.3806 | mm | 3.4078545 | printed | table 1B |
| f_5 | focal length | position 5 | 345.44 | mm | 2.5908 | printed | table 1B |
| f_6 | focal length | position 6 | 264.16 | mm | 1.9812 | printed | table 1B |
| f_7 | focal length | position 7 | 203.2 | mm | 1.524 | printed | table 1B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is a picture between the third and the fourth lens, so the final picture is upright and the
  traced focal length is negative. The table gives its size.
- The printed distance from the stop to the picture is 6.785 inches. The paraxial image comes out
  0.3 to 1.1 % away from it and is used here.
- The parabolic surfaces are surfaces 1 and 11 (K = -1).
- The picture surface is curved, with a radius of -6.785 inches.
- The focal lengths come out 0.1 to 0.7 % longer than printed at all positions. The printed ones are
  rounded and the index is given as "approximately 4.003".
- The table was read by an AI from the text of the patent and traced before it was taken.
