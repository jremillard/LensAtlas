# Camera lens, 1 elements, 10 mm, f/2.8

- lens: US5978140A/embodiment-2
- source: US5978140A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Method for designing
diffractive lenses". It has 1 elements and 2 aspheric surfaces. The focal length is 10 mm at f/2.8,
with a half field of 23.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.297 | 2 | 1.80518 / 25.4 | element 1, diffractive, asphere |
| 2 | 3.615 | 1 | air | asphere |
| 3 | infinity | 5.5 | 1.6968 / 55.5 | plate |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 3 | 1.51633 / 64.1 | plate |
| 6 | infinity | -0.04290573 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.35E-03 | 2.6E-04 | -3.05E-05 | 1.38E-05 |
| 2 | 0 | 8.9E-03 | 2.92E-03 | -1.03E-03 | 6.78E-04 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -0.0070965 | -0.00016587 | -5.2041E-06 | -1.0032E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.064 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is printed as 10.00 mm; the table gives 10.056 mm.
- Misprint corrected: the first phase coefficient P2 is printed as -1.2450 x 10^-1 and taken as
  -1.2450 x 10^1. The printed focal length of the diffractive face alone, 70.457 mm, and the printed
  heights of the zones prove it.
- The phase is printed in waves of 570 nm and is multiplied by this wavelength here: C2 = 0.00057 P2
  and so on.
- The spaces in front of the two glass plates are not printed; 1 mm is taken for each. They do not
  change the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
