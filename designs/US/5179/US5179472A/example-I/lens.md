# Zoom lens, 11 elements, 5.755 to 42.755 mm

- lens: US5179472A/example-I
- source: US5179472A
- example: Example I, table I-I in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.755 to 42.755
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 11 elements and 2
aspheric surfaces. The focal length is 5.755 to 42.755 mm. The table gives 2 positions.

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
| 1 | 5.755 | 0.5 | 13.5 | 7.5 | 6.027567 |
| 2 | 42.755 | 12.5 | 1.5 | 7.5 | 6.03031 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.263 | 1.1 | 1.81264 | element 1 |
| 2 | 20.273 | 5.47 | 1.59143 | element 2 |
| 3 | -70.547 | 0.2 | air |  |
| 4 | 15.444 | 3.36 | 1.59143 | element 3 |
| 5 | 44.457 | d5 | air |  |
| 6 | 71.425 | 0.72 | 1.83929 | element 4 |
| 7 | 6.965 | 2.48 | air |  |
| 8 | -8.291 | 0.72 | 1.7762 | element 5 |
| 9 | 6.279 | 2.18 | 1.81264 | element 6 |
| 10 | -59.579 | d10 | air |  |
| 11 | 14.669001 | 2.5 | 1.59143 | element 7, asphere |
| 12 | -83.488 | d12 | air |  |
| 13 | 11.051 | 3 | 1.59143 | element 8, asphere |
| 14 | -22.741 | 0.5 | air |  |
| 15 | 59.214 | 0.72 | 1.81264 | element 9 |
| 16 | 8.386 | 0.48 | air |  |
| 17 | 10.911 | 2.9 | 1.59143 | element 10 |
| 18 | -43.016 | 0 | air |  |
| 19 | infinity | 6.4 | 1.51825 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.0612199 | -6.941958E-05 | -1.590088E-06 | 7.273377E-09 |
| 13 | -2.02458 | -6.088017E-06 | -1.647785E-08 | 3.198951E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.755 | mm | 0.023 | printed | Example I, table I-I in text.md |
| f_2 | focal length | position 2 | 42.755 | mm | 0.171 | printed | Example I, table I-I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls K the eccentricity; its formula is only printed as a picture. The rays come
  together if the root in it is 1 - K C² Y², so a sphere has K = 1. The conic constants here are the
  printed ones minus 1.
- The filter plate (surfaces 19 and 20) is printed 7.8 mm behind the last lens. The picture would
  then lie inside the plate. The text says that this distance may be changed. Used here: 0, as in
  US5285316A.
- The stop lies close in front of the third group (surface 11), without a number.
- The table was read by an AI from the text of the patent and traced before it was taken.
