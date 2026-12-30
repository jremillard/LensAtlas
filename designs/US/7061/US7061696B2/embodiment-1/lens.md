# Camera lens, 3 elements, 3.94 mm, f/4

- lens: US7061696B2/embodiment-1
- source: US7061696B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 4
- half_field_deg: 30.35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fujinon Corporation from the patent "Single focus lens with particular optical
distortion". It has 3 elements and 4 aspheric surfaces. The focal length is 3.94 mm at f/4, with a
half field of 30.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the conic constant as one more than the usual one. K here is the usual one.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 1.4638 | 1.18 | 1.50614 / 56.4 | element 1, asphere |
| 3 | 2.3464 | 0.82 | air | asphere |
| 4 | 2.0905 | 0.77 | 1.50614 / 56.4 | element 2, asphere |
| 5 | 2.7466 | 1.18 | air | asphere |
| 6 | infinity | 0.6 | 1.5168 / 64.2 | element 3 |
| 7 | infinity | 0.03594698 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -5.0691 | 0 | 2.0632E-01 | 0 | -9.1075E-02 | 0 | -6.0637E-03 | 0 | 5.5267E-03 |
| 3 | -10.6249 | 0 | 8.9875E-02 | 0 | 1.0112E-01 | 0 | -4.1842E-02 | 0 | 1.1947E-02 |
| 4 | -5.6459 | -6.3908E-03 | -1.5026E-02 | -3.951E-02 | 3.0353E-03 | 4.4656E-03 | 5.6359E-04 | -2.1899E-03 | 1.8562E-03 |
| 5 | -9.8133 | 4.03E-02 | 2.2635E-02 | -1.1799E-01 | 3.5354E-02 | 2.6899E-02 | -1.212E-02 | -5.0708E-03 | 2.4476E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.025 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length calculated from the table is 3.959 mm, the printed one 3.94 mm.
- The older patent US6882483B1 prints the same two lenses, with the stop distance as 1.10 instead of
  0.10.
- The table was read by an AI from the text of the patent and traced before it was taken.
