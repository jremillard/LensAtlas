# Camera lens, 3 elements, 4.08 mm, f/4

- lens: US7061696B2/embodiment-2
- source: US7061696B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: 4
- half_field_deg: 29.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fujinon Corporation from the patent "Single focus lens with particular optical
distortion". It has 3 elements and 4 aspheric surfaces. The focal length is 4.08 mm at f/4, with a
half field of 29.45 degrees.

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
- Half field: 29.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 1.4586 | 1.2 | 1.49023 / 57.5 | element 1, asphere |
| 3 | 2.348 | 0.81 | air | asphere |
| 4 | 2.0914 | 0.76 | 1.49023 / 57.5 | element 2, asphere |
| 5 | 2.7489 | 1.3 | air | asphere |
| 6 | infinity | 0.6 | 1.5168 / 64.2 | element 3 |
| 7 | infinity | 0.004689619 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -5.0691 | 3.4526E-06 | 2.0632E-01 | 1.471E-07 | -9.1075E-02 | 0 | -6.0637E-03 | 0 | 5.5267E-03 |
| 3 | -10.6253 | -2.0968E-05 | 8.9873E-02 | -1.272E-06 | 1.0112E-01 | 0 | -4.1842E-02 | 0 | 1.1947E-02 |
| 4 | -5.6459 | -6.3881E-03 | -1.5025E-02 | -3.9507E-02 | 3.0357E-03 | 4.4661E-03 | 5.6364E-04 | -2.1898E-03 | 1.8562E-03 |
| 5 | -9.8133 | 4.0299E-02 | 2.2634E-02 | -1.1799E-01 | 3.5353E-02 | 2.6899E-02 | -1.212E-02 | -5.071E-03 | 2.4476E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.025 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows of the aspheric terms of surfaces 1 and 2 of the patent (rows 2 and 3 here) are printed
  one column too far to the right. Read so, the picture is sharp; as printed it is blurred by 0.6
  mm. The terms A8 and A10 of these rows are lost by the shift and were taken from embodiment 1,
  which has the same terms.
- The focal length calculated from the table is 4.074 mm, the printed one 4.08 mm.
- The older patent US6882483B1 prints the same two lenses, with the stop distance as 1.10 instead of
  0.10.
- The table was read by an AI from the text of the patent and traced before it was taken.
