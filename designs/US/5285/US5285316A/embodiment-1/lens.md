# Zoom lens, 11 elements, 5.607 to 42.748 mm

- lens: US5285316A/embodiment-1
- source: US5285316A
- example: First embodiment in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- focal_length_mm: 5.607 to 42.748
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 2
aspheric surfaces. The focal length is 5.607 to 42.748 mm. The table gives 6 positions.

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
| 1 | 5.607 | 0.5 | 8.2 | 7.5 | 0 | 6.029519 | 5.3 |
| 2 | 8.236 | 3.5 | 6.4 | 6.34 | 1.16 | 6.028466 | 4.1 |
| 3 | 13.238 | 6.5 | 4.6 | 5.03 | 2.47 | 6.033399 | 2.9 |
| 4 | 19.227 | 8.5 | 3.4 | 4.32 | 3.18 | 6.037236 | 2.1 |
| 5 | 28.635 | 10.5 | 2.2 | 4.54 | 2.96 | 6.041755 | 1.3 |
| 6 | 42.748 | 12.5 | 1 | 7.5 | 0 | 6.039345 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.171 | 1.1 | 1.81264 | element 1 |
| 2 | 20.542 | 5.41 | 1.59143 | element 2 |
| 3 | -70.255 | 0.2 | air |  |
| 4 | 15.311 | 3.21 | 1.59143 | element 3 |
| 5 | 38.612 | d5 | air |  |
| 6 | 71.425 | 0.72 | 1.83929 | element 4 |
| 7 | 6.967 | 2.5 | air |  |
| 8 | -8.213 | 0.72 | 1.7762 | element 5 |
| 9 | 8 | 1.76 | 1.85504 | element 6 |
| 10 | -92.558 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 13.647406 | 2.5 | 1.59143 | element 7, asphere |
| 13 | -181.777 | d13 | air |  |
| 14 | 11.984229 | 3 | 1.59143 | element 8, asphere |
| 15 | -23.283 | 0.5 | air |  |
| 16 | 48.416 | 0.72 | 1.81264 | element 9 |
| 17 | 8.424 | 0.48 | air |  |
| 18 | 10.069 | 2.9 | 1.59143 | element 10 |
| 19 | -37.886 | d19 | air |  |
| 20 | infinity | 6.4 | 1.51825 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.7312 | -4.3416E-05 | -1.6484E-06 | 7.2691E-09 |
| 14 | -2.7195 | 6.334E-06 | 2.8422E-08 | 3.061E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.607 | mm | 0.0224 | printed | First embodiment in text.md |
| f_2 | focal length | position 2 | 8.236 | mm | 0.0329 | printed | First embodiment in text.md |
| f_3 | focal length | position 3 | 13.238 | mm | 0.053 | printed | First embodiment in text.md |
| f_4 | focal length | position 4 | 19.227 | mm | 0.0769 | printed | First embodiment in text.md |
| f_5 | focal length | position 5 | 28.635 | mm | 0.115 | printed | First embodiment in text.md |
| f_6 | focal length | position 6 | 42.748 | mm | 0.171 | printed | First embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls K the eccentricity; its formula is only printed as a picture. The rays come
  together if the root in it is 1 - K C² Y², so a sphere has K = 1. The conic constants here are the
  printed ones minus 1.
- The text gives three ways to move the stop. Used here: column B_o of its table, distances of 5.3,
  4.1, 2.9, 2.1, 1.3 and 0.5 mm in front of the third group; the aberration curves of the patent are
  for this one. Column A_o is an older lens with the stop fixed at 0.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
