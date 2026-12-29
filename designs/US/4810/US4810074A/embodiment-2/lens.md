# Camera lens, 4 elements, 100 mm, f/2.6

- lens: US4810074A/embodiment-2
- source: US4810074A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.6
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
4 elements and one aspheric surface. The focal length is 100 mm at f/2.6, with a half field of 31.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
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
| 1 | 34.922 | 13.06 | 1.6968 / 56.47 | element 1 |
| 2 | 82 | 4.72 | air |  |
| 3 | -105.556 | 2.78 | 1.5927 / 35.3 | element 2 |
| 4 | 31.673 | 4.44 | air |  |
| 5 | 58.7 | 11.39 | 1.7545 / 51.57 | element 3 |
| 6 | -52.749 | 0.69 | air |  |
| 7 | -70.918 | 4.44 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -5624.9 | 73.159539 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.3497E-06 | -1.3362E-10 | 4.5618E-12 | 1.0698E-17 | -1.2572E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Asphere: some exponents of the coefficients stand on a line of their own in the text. They were
  put back so that the coefficients give the deviations d(h) which the patent prints.
