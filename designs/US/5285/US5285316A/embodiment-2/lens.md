# Zoom lens, 11 elements, 5.563 to 42.751 mm

- lens: US5285316A/embodiment-2
- source: US5285316A
- example: Second embodiment in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.563 to 42.751
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 2
aspheric surfaces. The focal length is 5.563 to 42.751 mm. The table gives 5 positions.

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
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d18 | d20 |
|---|---|---|---|---|---|---|
| 1 | 5.563 | 0.5 | 13.5 | 7.5 | 0 | 6.030704 |
| 2 | 8.153 | 3.5 | 10.5 | 6.25 | 1.25 | 6.03006 |
| 3 | 13.102 | 6.5 | 7.5 | 4.8 | 2.7 | 6.03693 |
| 4 | 28.694 | 10.5 | 3.5 | 3.86 | 3.64 | 6.032888 |
| 5 | 42.751 | 12.5 | 1.5 | 6.51 | 0.99 | 6.035276 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.867 | 1.1 | 1.81264 | element 1 |
| 2 | 20.302 | 5.42 | 1.59143 | element 2 |
| 3 | -73.868 | 0.2 | air |  |
| 4 | 15.688 | 3.24 | 1.59143 | element 3 |
| 5 | 43.289 | d5 | air |  |
| 6 | 50.028 | 0.72 | 1.83929 | element 4 |
| 7 | 7.107 | 2.51 | air |  |
| 8 | -7.952 | 0.72 | 1.7762 | element 5 |
| 9 | 5.84 | 2.24 | 1.81264 | element 6 |
| 10 | -149.759 | d10 | air |  |
| 11 | 13.97624 | 2.5 | 1.59143 | element 7, asphere |
| 12 | -84.969 | d12 | air |  |
| 13 | 10.786 | 3 | 1.67341 | element 8 |
| 14 | -17.149 | 0.5 | air |  |
| 15 | -16.579 | 0.72 | 1.81264 | element 9 |
| 16 | 12.562 | 0.48 | air |  |
| 17 | 13.327647 | 2.9 | 1.59143 | element 10, asphere |
| 18 | -17.889 | d18 | air |  |
| 19 | infinity | 6.4 | 1.51825 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.00294 | -7.3863E-05 | -1.5729E-06 | 7.2735E-09 |
| 17 | 0.2764 | -3.5839E-04 | -1.5152E-06 | -2.0539E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.563 | mm | 0.0223 | printed | Second embodiment in text.md |
| f_2 | focal length | position 2 | 8.153 | mm | 0.0326 | printed | Second embodiment in text.md |
| f_3 | focal length | position 3 | 13.102 | mm | 0.0524 | printed | Second embodiment in text.md |
| f_4 | focal length | position 4 | 28.694 | mm | 0.115 | printed | Second embodiment in text.md |
| f_5 | focal length | position 5 | 42.751 | mm | 0.171 | printed | Second embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls K the eccentricity; its formula is only printed as a picture. The rays come
  together if the root in it is 1 - K C² Y², so a sphere has K = 1. The conic constants here are the
  printed ones minus 1.
- The stop moves between surfaces 10 and 11; the text gives several ways.
- Position 4 of the table (f = 19.100) repeats the spaces of position 3, a misprint. It is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
