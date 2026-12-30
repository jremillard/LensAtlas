# Camera lens, 4 elements, 1 mm, f/2.8

- lens: US4521084A/embodiment-1
- source: US4521084A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 32.15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 4
elements and 1 aspheric surface. The focal length is 1 mm at f/2.8, with a half field of 32.15
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a shortest focal length of 1.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.324 | 0.116 | 1.7725 / 49.66 | element 1 |
| 2 | 0.737 | 0.025 | air |  |
| 3 | -3.039 | 0.023 | 1.80519 / 25.43 | element 2, asphere |
| 4 | 0.496 | 0.071 | air |  |
| 5 | 0.541 | 0.131 | 1.51742 / 52.41 | element 3 |
| 6 | -0.423 | 0.159 | air |  |
| 7 | -0.232 | 0.046 | 1.48749 / 70.15 | element 4 |
| 8 | -0.65 | 0.4403393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.608E+00 | 9.668E+00 | -3.809E+02 | -3.716E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0044 | printed | Embodiment 1 in text.md |
| overall_length | length from surface 1 to the paraxial focus |  | 1.01 | mm | 0.006 | printed | telephoto ratio, Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4 as the stop is a choice, not from the patent: with it the picture is sharp up to the
  edge, with the first surface as the stop it is not.
- The patent prints the lengths with three decimals only; so the focal length comes out up to 0.9 %
  off.
- The table was read by an AI from the text of the patent and traced before it was taken.
