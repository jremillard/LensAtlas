# Scanner lens, 6 elements, 64.1 mm, f/4

- lens: US6285507B1/example-3
- source: US6285507B1
- example: Example 3, table 3, in text.md
- type: scanner lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 64.1
- f_number: 4
- magnification: -0.158
- wavelength_um: 0.5876
- reading: AI

## Description

A scanner lens by Minolta Co., Ltd. from the patent "Color image reading lens system". It has 6
elements and 1 aspheric surface. The focal length is 64.1 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r^6 in mm at the design
  wavelength of 587.6 nm, first order. At another wavelength λ the path is φ λ / 587.6. A negative
  C2 focuses.

## System

- Object at a distance of 427.2 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.851 | 3.362 | 1.805 / 46.5 | element 1 |
| 2 | 72.484 | 0.5 | air |  |
| 3 | 17.876 | 1.792 | 1.8061 / 24.4 | element 2 |
| 4 | 12.209 | 1.939 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | -1248.267 | 1.5 | 1.516 / 52.3 | element 3 |
| 7 | 47.251 | 10.584 | air |  |
| 8 | -11.311 | 1.51 | 1.845 / 23.5 | element 4 |
| 9 | -16.753 | 0.5 | air |  |
| 10 | -36.719 | 5.313 | 1.805 / 46.5 | element 5 |
| 11 | -18.449 | 27.804 | air |  |
| 12 | 200 | 5.558 | 1.493 / 58 | element 6, diffractive |
| 13 | -80 | 40.03093 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 1.2372E-06 | -3.0729E-09 | 9.6221E-12 | 8.7518E-15 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 12 | -0.0002421 | 2.6934999999999996E-07 | -4.935100000000001E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 64.1 | mm | 0.256 | printed | Example 3, table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the phase as (2π/λ0)(B1 H² + B2 H⁴ + B3 H⁶), λ0 = 587.56 nm, so B1, B2 and B3
  are optical path in mm.
- The printed magnification fixes the object distance. The patent does not print the distance
  itself, the number here is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
