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
- Stop: surface 11. It moves with the zoom.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d19 | d21 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 5.563 | 0.5 | 7 | 7.5 | 0 | 6.030704 | 6.5 |
| 2 | 8.153 | 3.5 | 4 | 6.25 | 1.25 | 6.03006 | 6.5 |
| 3 | 13.102 | 6.5 | 3 | 4.8 | 2.7 | 6.03693 | 4.5 |
| 4 | 28.694 | 10.5 | 2 | 3.86 | 3.64 | 6.032888 | 1.5 |
| 5 | 42.751 | 12.5 | 1 | 6.51 | 0.99 | 6.035276 | 0.5 |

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
| 11 | infinity | d11 | air | stop |
| 12 | 13.97624 | 2.5 | 1.59143 | element 7, asphere |
| 13 | -84.969 | d13 | air |  |
| 14 | 10.786 | 3 | 1.67341 | element 8 |
| 15 | -17.149 | 0.5 | air |  |
| 16 | -16.579 | 0.72 | 1.81264 | element 9 |
| 17 | 12.562 | 0.48 | air |  |
| 18 | 13.327647 | 2.9 | 1.59143 | element 10, asphere |
| 19 | -17.889 | d19 | air |  |
| 20 | infinity | 6.4 | 1.51825 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.00294 | -7.3863E-05 | -1.5729E-06 | 7.2735E-09 |
| 18 | 0.2764 | -3.5839E-04 | -1.5152E-06 | -2.0539E-08 |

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
- Position 4 of the table (f = 19.100) repeats the spaces of position 3, a misprint. It is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The stop distances are column B_o' of a table in the text: 6.5, 6.5, 4.5, 2.5, 1.5 and 0.5 mm in
  front of the third group for its six positions (the fourth is left out here).
