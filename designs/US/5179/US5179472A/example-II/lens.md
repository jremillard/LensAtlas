# Zoom lens, 11 elements, 5.687 to 42.753 mm

- lens: US5179472A/example-II
- source: US5179472A
- example: Example II, table II-I in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.687 to 42.753
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 2
aspheric surfaces. The focal length is 5.687 to 42.753 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm); the patent says so. It prints no Abbe numbers.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d20 |
|---|---|---|---|---|---|
| 1 | 5.687 | 0.5 | 13.5 | 7.5 | 6.032825 |
| 2 | 42.753 | 12.5 | 1.5 | 7.5 | 6.046223 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.616 | 1.1 | 1.81264 | element 1 |
| 2 | 19.942 | 5.52 | 1.59143 | element 2 |
| 3 | -73.124 | 0.2 | air |  |
| 4 | 15.998 | 3.26 | 1.59143 | element 3 |
| 5 | 47.91 | d5 | air |  |
| 6 | 71.416 | 0.72 | 1.83929 | element 4 |
| 7 | 7.072 | 2.38 | air |  |
| 8 | -8.842 | 0.72 | 1.7762 | element 5 |
| 9 | 5.91 | 2.22 | 1.81264 | element 6 |
| 10 | -134.696 | d10 | air |  |
| 11 | 12.6515 | 2.5 | 1.59143 | element 7, asphere |
| 12 | infinity | d12 | air |  |
| 13 | 9.862 | 3 | 1.67341 | element 8 |
| 14 | -20.847 | 0.5 | air |  |
| 15 | -19.857 | 0.72 | 1.81264 | element 9 |
| 16 | 10.744 | 0.48 | air |  |
| 17 | 12.404799 | 2.9 | 1.59143 | element 10, asphere |
| 18 | -17.061 | 0 | air |  |
| 19 | infinity | 6.4 | 1.51825 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0.065024 | -8.679398E-05 | -1.563098E-06 | 7.274023E-09 |
| 17 | -0.2535523 | -3.876448E-04 | -1.517197E-06 | -2.053923E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.687 | mm | 0.0227 | printed | Example II, table II-I in text.md |
| f_2 | focal length | position 2 | 42.753 | mm | 0.171 | printed | Example II, table II-I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls K the eccentricity; its formula is only printed as a picture. The rays come
  together if the root in it is 1 - K C² Y², so a sphere has K = 1. The conic constants here are the
  printed ones minus 1.
- A3 is printed as -1.563098E-7 (surface 11) and -1.517197E-7 (surface 17). Used here: E-6 for both,
  as in the nearly equal lenses of US5285316A (-1.5729E-6 and -1.5152E-6). The rays then come
  together far better.
- The filter plate (surfaces 19 and 20) is printed 7.8 mm behind the last lens. The picture would
  then lie inside the plate. The text says that this distance may be changed. Used here: 0, as in
  US5285316A.
- The stop lies close in front of the third group (surface 11), without a number.
- The table was read by an AI from the text of the patent and traced before it was taken.
