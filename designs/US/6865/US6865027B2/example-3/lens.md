# Zoom lens, 10 elements, 29 to 101.3 mm, f/4.12 to 5.83

- lens: US6865027B2/example-3
- source: US6865027B2
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.3
- f_number: 4.12 to 5.83
- half_field_deg: 36.75 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the same". It has
10 elements and 2 aspheric surfaces. The focal length is 29 to 101.3 mm at f/4.12 to 5.83, with a
half field of 36.75 to 12.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the d line, first
  order. At another wavelength λ the path is φ λ / 587.56. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.12 | 36.75 | 2.74 | 28.98 | 3.06 | 46.93619 |
| 2 | 50 | not given | not given | 10.65 | 13.28 | 1.64 | 61.35863 |
| 3 | 101.3 | 5.83 | 12.2 | 32.42 | 1.62 | 0.85 | 73.6807 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.925 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 38.578 | 7.12 | 1.726 / 53.6 | element 2 |
| 3 | 300.006 | d3 | air |  |
| 4 | -33967.69 | 1.5 | 1.83481 / 42.7 | element 3, asphere |
| 5 | 16.908 | 6.31 | air |  |
| 6 | -221.855 | 1.5 | 1.48749 / 70.2 | element 4 |
| 7 | 18.175 | 5.54 | 1.85026 / 32.3 | element 5, diffractive |
| 8 | 76.281 | d8 | air |  |
| 9 | infinity | 2.75 | air | stop |
| 10 | 19.594 | 3.94 | 1.71999 / 50.2 | element 6 |
| 11 | -23.797 | 1.5 | 1.834 / 37.2 | element 7 |
| 12 | 87.028 | 4.38 | air |  |
| 13 | -56.402 | 1.5 | 1.68893 / 31.1 | element 8 |
| 14 | -127.986 | d14 | air |  |
| 15 | 24.061 | 3.63 | 1.48749 / 70.2 | element 9 |
| 16 | -26.752 | 0.5 | air |  |
| 17 | -223.857 | 1.5 | 1.83481 / 42.7 | element 10, asphere |
| 18 | 37.938 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -503997000000000 | 4.01231E-06 | -3.78566E-09 | 2.39505E-12 |
| 17 | 386.7746 | -4.15791E-05 | -8.15495E-08 | 4.15887E-11 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 7 | 8.6851E-05 | 9.06001E-07 | -7.042E-09 | 1.551E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- The table of the aspheric terms names r18, the mark in the lens table stands at r17. With surface
  17 the light on the axis focuses, with surface 18 not at all.
- The table was read by an AI from the text of the patent and traced before it was taken.
