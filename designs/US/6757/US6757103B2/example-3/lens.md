# Zoom lens, 10 elements, 39.14 to 106.7 mm, f/3.89 to 8.28

- lens: US6757103B2/example-3
- source: US6757103B2
- example: Numerical example 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 106.7
- f_number: 3.89 to 8.28
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical equipment using the
same". It has 10 elements and 1 aspheric surface. The focal length is 39.14 to 106.7 mm at f/3.89 to
8.28. The table gives 3 positions.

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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d7 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.14 | 3.89 | 1.39 | 3.65 | 15.82 | 4.923682 |
| 2 | 60 | 5.69 | 3.22 | 4.61 | 8.4 | 24.15179 |
| 3 | 106.7 | 8.28 | 12.64 | 1.28 | 0.8 | 57.08742 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -224.379 | 1.5 | 1.805 / 25.43 | element 1 |
| 2 | 128.901 | 0.15 | air |  |
| 3 | 20.888 | 2.83 | 1.603 / 60.64 | element 2 |
| 4 | 221.666 | d4 | air |  |
| 5 | -38.442 | 1.5 | 1.487 / 70.23 | element 3 |
| 6 | 65.285 | 1.38 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -24.879 | 1.5 | 1.487 / 70.23 | element 4 |
| 9 | -71.521 | 0.15 | air |  |
| 10 | 18.484 | 1.9 | 1.805 / 25.42 | element 5 |
| 11 | 123.039 | 1.2 | air |  |
| 12 | 38.208 | 1.5 | 1.805 / 25.42 | element 6 |
| 13 | 10.158 | 4.14 | 1.564 / 60.67 | element 7 |
| 14 | -32.564 | d14 | air | asphere |
| 15 | -17.897 | 2.84 | 1.805 / 25.42 | element 8 |
| 16 | -15.296 | 0.15 | air |  |
| 17 | -17.195 | 1.8 | 1.589 / 61.14 | element 9 |
| 18 | -97.849 | 2.16 | air |  |
| 19 | -34.435 | 1.8 | 1.487 / 70.23 | element 10, diffractive |
| 20 | 4738.693 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 5.347E-05 | 6.611E-08 | -7.341E-10 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 19 | 1.5935E-04 | -1.434E-07 | -4.869E-09 | 2.492E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | Numerical example 3 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | Numerical example 3 in text.md |
| f_3 | focal length | position 3 | 106.7 | mm | 0.427 | printed | Numerical example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 59.746), `f_3`
  (calculated 106.09). The printed focal lengths are rounded or belong to slightly other spaces.
- The terms C1, C2, … of the patent belong to h², h⁴, … and have the unit of a path (phase times
  wavelength / 2π); with this reading the printed focal lengths follow.
- The marks *D and *AL stand between two rows. The asphere is surface 14: only there does the light
  on the axis focus. The diffractive surface is taken as surface 19 in the same way.
- Misprint corrected: n8 is printed as 18.05; 1.805 is used, with which all focal lengths follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
