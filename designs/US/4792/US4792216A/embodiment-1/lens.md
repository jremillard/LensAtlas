# Photographic lens, 4 elements, 100 mm, f/2.88

- lens: US4792216A/embodiment-1
- source: US4792216A
- example: Embodiment 1 in text.md
- type: photographic lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.88
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system".
It has 4 elements and 1 aspheric surface. The focal length is 100 mm at f/2.88, with a half field of
32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.77 | 9.81 | 1.713 / 53.93 | element 1 |
| 2 | 107.72 | 2.35 | air |  |
| 3 | -160.43 | 4 | 1.80518 / 25.43 | element 2 |
| 4 | 80.97 | 8.64 | air |  |
| 5 | 118.25 | 5.6 | 1.805 / 40.97 | element 3 |
| 6 | -118.25 | 22.37 | air |  |
| 7 | -19.13 | 3.5 | 1.4914 / 57.82 | element 4 |
| 8 | -29.74 | 42.93534 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | 3.458E-08 | -1.626E-08 | 6.396E-11 | -1.981E-13 | 3.079E-16 | -2.394E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| f_g1 | focal length, surfaces 7 to 8 |  | -122.4 | mm | 0.4896 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
