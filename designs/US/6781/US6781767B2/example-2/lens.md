# Zoom lens for a fixed object to image distance, film scanning, example 2

- lens: US6781767B2/example-2
- source: US6781767B2
- example: Example 2 in text.md
- type: finite-distance zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53.305 to 60.606
- magnification: -0.65 to -1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A finite-distance zoom lens by Minolta Co., Ltd. from the patent "Zoom optical system with a
prescribed conjugate distance". It has 15 elements with spherical surfaces only. The focal length is
53.305 to 60.606 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d6 | d14 | d27 | d29 |
|---|---|---|---|---|---|---|
| 1 | 53.305 | 50 | 57.202 | 8.642 | 18.998 | 30.7 |
| 2 | 60.606 | 50 | 18.765 | 16.558 | 49.518 | 30.6956 |
| 3 | 57.439 | 50 | 7.794 | 4.92 | 72.128 | 30.68943 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 8 | air |  |
| 3 | -2618.281 | 4 | 1.75 / 25.14 | element 2 |
| 4 | 59.123 | 8.281 | air |  |
| 5 | 85.194 | 7 | 1.80518 / 25.43 | element 3 |
| 6 | -2689.401 | d6 | air |  |
| 7 | 42.782 | 5.104 | 1.72825 / 28.46 | element 4 |
| 8 | 565.7 | 0.712 | air |  |
| 9 | 29.061 | 2 | 1.69895 / 30.13 | element 5 |
| 10 | 19.023 | 1.098 | air |  |
| 11 | 19.056 | 6.907 | 1.4931 / 83.58 | element 6 |
| 12 | -81.617 | 2 | 1.58144 / 40.75 | element 7 |
| 13 | 23.361 | 2 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -43.613 | 6.59 | 1.4931 / 83.58 | element 8 |
| 16 | -18.902 | 5 | 1.6393 / 44.87 | element 9 |
| 17 | 58.691 | 1.175 | air |  |
| 18 | 74.652 | 8.177 | 1.4931 / 83.58 | element 10 |
| 19 | -39.793 | 1.075 | air |  |
| 20 | 39.752 | 11.044 | 1.4931 / 83.58 | element 11 |
| 21 | -60.357 | 0.7 | air |  |
| 22 | infinity | 5 | 1.5168 / 64.2 | element 12 |
| 23 | infinity | 2 | air |  |
| 24 | 49.803 | 7.953 | 1.84666 / 23.82 | element 13 |
| 25 | -98.871 | 2.43 | air |  |
| 26 | -45.196 | 3 | 1.72151 / 29.23 | element 14 |
| 27 | 31.077 | d27 | air |  |
| 28 | infinity | 11.26 | 1.5168 / 64.2 | element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_2 | magnification at position 2 | object 50 mm before surface 1 | -1.1 |  | 0.005 | printed | the variable distances in text.md |
| m_3 | magnification at position 3 | object 50 mm before surface 1 | -1.5 |  | 0.005 | printed | the variable distances in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance (50 mm) is not printed. It was found from the table: only there do the
  magnifications of positions 2 and 3 become -1.1 and -1.5 as printed, and the image then stays in
  place at all three positions (30.70 to 30.71 mm behind the last surface).
- **Doubtful values:** a ray tracer gives another value than this: the magnification of position 1,
  printed as -0.6 (calculated -0.65).
- The table was read by an AI from the text of the patent and traced before it was taken.
