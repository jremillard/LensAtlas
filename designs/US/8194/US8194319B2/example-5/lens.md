# Zoom lens, 11 elements, 5.82 to 70.22 mm, f/2.88 to f/3.8, diffractive

- lens: US8194319B2/example-5
- source: US8194319B2
- example: Fifth Numerical Example, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.82 to 70.22
- f_number: 2.88 to 3.56
- half_field_deg: 31.7 to 2.93
- wavelength_um: 0.5876
- reading: AI

## Description

A 12 times zoom lens for small cameras by Canon from the patent "Optical system and optical
apparatus including the same". Two layers of resin filled with tiny particles of titanium oxide,
each with a diffractive face, correct the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, see the notes.

| position | focal length | F-number | half field (deg) | d6 | d12 | d13 | d19 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.82 | 2.88 | 31.7 | 0.8 | 31 | 5.87 | 1.1 | 3 | 10.37 |
| 2 | 18.45 | 3.8 | 11 | 13.01 | 11.16 | 2.72 | 1.71 | 4.95 | 15.444 |
| 3 | 70.22 | 3.56 | 2.93 | 28.48 | 1.35 | 1.36 | 4.39 | 6.27 | 8.456 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.8532 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 30.2616 | 0.37 | 1.70877 / 21.63 | resin layer, diffractive |
| 3 | 32.1752 | 3.78 | 1.60311 / 60.64 | element 3 |
| 4 | -3291.2034 | 0.15 | air |  |
| 5 | 31.3617 | 2.12 | 1.62041 / 60.29 | element 4 |
| 6 | 98.387 | d6 | air |  |
| 7 | 62.3065 | 0.89 | 1.77250 / 49.60 | element 5 |
| 8 | 9.2698 | 3.32 | air |  |
| 9 | -65.1459 | 0.71 | 1.77250 / 49.60 | element 6 |
| 10 | 16.7984 | 3.37 | air |  |
| 11 | 18.9762 | 1.49 | 1.92286 / 18.90 | element 7 |
| 12 | 42.4232 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 8.4326 | 3.1 | 1.58913 / 61.15 | element 8, asphere |
| 15 | 120.5757 | 3.34 | air |  |
| 16 | 79.5816 | 0.9 | 1.90366 / 31.32 | element 9 |
| 17 | 8.7262 | 0.6 | air |  |
| 18 | 18.5528 | 1.74 | 1.48749 / 70.23 | element 10 |
| 19 | -15.4413 | d19 | air |  |
| 20 | infinity | d20 | air | second stop |
| 21 | 13.215 | 2.82 | 1.71300 / 53.87 | element 11 |
| 22 | -32.2934 | 0.55 | 1.70877 / 21.63 | resin layer, diffractive |
| 23 | -15.2127 | 0.94 | 1.68893 / 31.07 | element 13 |
| 24 | 22.8471 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -0.656135 | 7.61281E-06 | 2.28418E-07 | -1.80542E-09 | 2.02947E-10 |

| surface | C2 |
|---|---|
| 2 | -8.4478E-05 |
| 22 | -3.03602E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.82 | mm | 0.0233 | printed | lens table of Fifth Numerical Example in text.md |
| f_2 | focal length | position 2 | 18.45 | mm | 0.0738 | printed | lens table of Fifth Numerical Example in text.md |
| f_3 | focal length | position 3 | 70.22 | mm | 0.281 | printed | lens table of Fifth Numerical Example in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 10.37 | mm | 0.03 | printed | lens table of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phase term C1 of the patent is C2 here. It counts as an added optical path in mm.
- The space d12 of the middle setting is printed as 16, without decimals. With it the focal length
  is 15.46 mm instead of 18.45. With 11.17 the printed value follows and the lens is sharp. So the
  text has probably lost the front of "11.16", which is used here.
- The patent prints one back focus, 10.37 mm. It fits the wide end. At the other settings the
  calculated focus is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
