# Zoom lens, 15 elements, 17.77 to 34.5 mm, f/2.9 to 3

- lens: US6639721B2/example-1
- source: US6639721B2
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.77 to 34.5
- f_number: 2.9 to 3
- half_field_deg: 50.6 to 32.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and optical apparatus using
the same". It has 15 elements and 2 aspheric surfaces. The focal length is 17.77 to 34.5 mm at f/2.9
to 3, with a half field of 50.6 to 32.1 degrees. The table gives 3 positions.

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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d27 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.77 | 2.9 | 50.6 | 21.5 | 0.73 | 7.84 | 0 | 40.05499 |
| 2 | 28.36 | not given | not given | 7.39 | 6.09 | 2.49 | 11.07 | 40.05298 |
| 3 | 34.5 | 3 | 32.1 | 3.62 | 8.56 | 0.01 | 17.84 | 40.06005 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.231 | 2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 22.013 | 13.51 | air |  |
| 3 | -152.35 | 1.2 | 1.883 / 40.8 | element 2 |
| 4 | 67.873 | 1.7 | air | diffractive |
| 5 | 238.556 | 3.15 | 1.84666 / 23.9 | element 3 |
| 6 | -161.947 | d6 | air |  |
| 7 | 66.264 | 1 | 1.874 / 35.3 | element 4 |
| 8 | 21.532 | 4.45 | 1.497 / 81.5 | element 5 |
| 9 | -370.756 | 0.15 | air |  |
| 10 | 31.22 | 4.35 | 1.71999 / 50.2 | element 6 |
| 11 | -68.333 | d11 | air |  |
| 12 | infinity | 2.51 | air | stop |
| 13 | -69.491 | 1.2 | 1.788 / 47.4 | element 7 |
| 14 | 106.031 | 2.17 | air |  |
| 15 | -37.017 | 2.2 | 1.651 / 56.2 | element 8 |
| 16 | 30.091 | 4.2 | 1.84666 / 23.9 | element 9 |
| 17 | -185.908 | 1.5 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 26.825 | 4.8 | 1.51742 / 52.4 | element 10 |
| 20 | -427.697 | 5 | 1.71999 / 50.2 | element 11 |
| 21 | -29.184 | 1 | 1.84666 / 23.9 | element 12 |
| 22 | -88.714 | 0.2 | air | diffractive |
| 23 | 49.188 | 1 | 1.84666 / 23.9 | element 13 |
| 24 | 25.77 | 0.9 | air |  |
| 25 | 31.363 | 9 | 1.497 / 81.5 | element 14 |
| 26 | -31.375 | 1 | 1.8061 / 40.9 | element 15 |
| 27 | -55.827 | d27 | air | asphere |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.818996E-06 | -9.231865E-09 | 1.249208E-11 | -7.924879E-15 | 1.084347E-18 |
| 27 | 0 | 1.450897E-05 | 4.924021E-09 | 1.637347E-10 | -4.801349E-13 | 1.153104E-15 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 4 | 2.08913E-04 | 1.07048E-06 | -2.84697E-09 |
| 22 | -9.84866E-06 | -2.72723E-07 | -6.12148E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.77 | mm | 0.0711 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 34.5 | mm | 0.138 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- A plane surface without glass behind the stop group (printed as radius 0) is kept, as in the
  table.
- The fourth heading of the aspheric terms of surface 27 is printed as "c" again; it is read as "e",
  the term of h¹⁰.
- The table was read by an AI from the text of the patent and traced before it was taken.
