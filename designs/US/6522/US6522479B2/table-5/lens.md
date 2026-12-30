# Television zoom with a diffractive surface for auto focus, 8.3 to 120.2 mm, F/1.74 to F/2.14, embodiment 2

- lens: US6522479B2/table-5
- source: US6522479B2
- example: Embodiment 2, table 5 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.3 to 120.2
- f_number: 1.74 to 2.14
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for television cameras, by Fuji Photo Optical. A small group behind the stop vibrates
along the axis, so that the camera can tell which way to focus. A diffractive aspheric surface keeps
this group light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … + C10 r¹⁰ in mm at the d
  line, first order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses. The
  patent calls the terms E to I and gives neither unit nor design wavelength.

## System

- Object at infinity.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d10 | d18 | d21 | d40 |
|---|---|---|---|---|---|---|
| 1 | 8.3 | 1.74 | 0.8 | 50.33 | 4.37 | 10.459377 |
| 2 | 120.2 | 2.14 | 49.02 | 4.05 | 2.43 | 10.464582 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -208.32 | 2.25 | 1.80517 / 25.4 | element 1 |
| 2 | 143.9 | 6.01 | air |  |
| 3 | 521.99 | 6.17 | 1.43387 / 95.1 | element 2 |
| 4 | -191.41 | 0.12 | air |  |
| 5 | 273.76 | 7.84 | 1.43387 / 95.1 | element 3 |
| 6 | -161.35 | 6.65 | air |  |
| 7 | 121.98 | 7.84 | 1.603 / 65.4 | element 4 |
| 8 | -373.91 | 0.12 | air |  |
| 9 | 60.177 | 6.56 | 1.741 / 52.6 | element 5 |
| 10 | 163 | d10 | air |  |
| 11 | 49.253 | 0.8 | 1.8348 / 42.7 | element 6 |
| 12 | 14.164 | 5.79 | air |  |
| 13 | -55.261 | 0.75 | 1.816 / 46.6 | element 7 |
| 14 | 32.398 | 2.93 | air |  |
| 15 | 27.337 | 4.77 | 1.80517 / 25.4 | element 8 |
| 16 | -35.336 | 0.44 | air |  |
| 17 | -27.753 | 0.75 | 1.816 / 46.6 | element 9 |
| 18 | 123.95 | d18 | air |  |
| 19 | -25.646 | 0.81 | 1.755 / 52.3 | element 10 |
| 20 | 53.347 | 2.4 | 1.84665 / 23.9 | element 11 |
| 21 | -317.42 | d21 | air |  |
| 22 | infinity | 1.94 | air | stop |
| 23 | 157.066 | 4.77 | 1.575 / 41.5 | element 12, diffractive, asphere |
| 24 | -36.632 | 1.42 | air |  |
| 25 | 47.478 | 7 | 1.48749 / 70.4 | element 13 |
| 26 | -34.961 | 1.25 | 1.80609 / 40.9 | element 14 |
| 27 | -150.871 | 1 | air |  |
| 28 | 49.448 | 5.48 | 1.48749 / 70.4 | element 15 |
| 29 | -81.592 | 0.12 | air |  |
| 30 | 38.369 | 6.67 | 1.51453 / 54.7 | element 16 |
| 31 | -38.005 | 1.3 | 1.834 / 37.1 | element 17 |
| 32 | 22.963 | 2.27 | air |  |
| 33 | 35.939 | 9.01 | 1.51824 / 58.9 | element 18 |
| 34 | -23.203 | 1.25 | 1.804 / 46.6 | element 19 |
| 35 | -119.171 | 0.36 | air |  |
| 36 | 45.909 | 8.78 | 1.48749 / 70.4 | element 20 |
| 37 | -30.304 | 0 | air |  |
| 38 | infinity | 33 | 1.58266 / 46.4 | glass block |
| 39 | infinity | 13.2 | 1.51633 / 64 | glass block |
| 40 | infinity | d40 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | -0.000459 | -7.162937E-07 | 7.330643E-10 | 7.277318E-13 | -1.474951E-16 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 23 | -1.9216058E-05 | -2.968168E-08 | -4.6200137E-11 | -7.3316614E-14 | -1.1702427E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.3 | mm | 0.3 | printed | table |
| f_2 | focal length | position 2 | 120.2 | mm | 4 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: the patent prints the same range, 8.3 to 120.2, for both embodiments. From the
  tables it follows as 8.19 to 118.8 for embodiment 1 and 8.55 to 124.0 for embodiment 2, although
  the two lenses share the same front part and have the same image distance. The printed range seems
  to be a common, rounded value, so its tolerance is wide.
- The table was read by an AI from the text of the patent and traced before it was taken.
