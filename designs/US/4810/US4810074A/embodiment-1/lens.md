# Photographic lens, 4 elements, 100 mm, f/2.6

- lens: US4810074A/embodiment-1
- source: US4810074A
- example: Embodiment 1 in text.md
- type: photographic lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.6
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system".
It has 4 elements and 1 aspheric surface. The focal length is 100 mm at f/2.6, with a half field of
31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 3.33 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.797 | 12.5 | 1.6968 / 56.47 | element 1 |
| 2 | 73.428 | 4.17 | air |  |
| 3 | -98.118 | 2.78 | 1.6398 / 34.55 | element 2 |
| 4 | 30.798 | 3.33 | air |  |
| 5 | 58.221 | 9.72 | 1.7545 / 51.57 | element 3 |
| 6 | -54.01 | 0.69 | air |  |
| 7 | -93.422 | 4.44 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -530.957 | 75.10014 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -7.2853E-07 | 6.8589E-10 | 9.498E-12 | 8.5281E-17 | 5.1265E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
