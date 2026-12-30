# Camera lens, 4 elements, 1 mm, f/6.5

- lens: US4015897A/example-7
- source: US4015897A
- example: Example 7 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.5
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Four element lens system". It has
4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/6.5, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.039 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2291 | 0.092 | 1.4914 / 57.8 | element 1 |
| 2 | 1.3606 | 0.011 | air |  |
| 3 | 0.301477 | 0.036 | 1.5679 / 34.6 | element 2, asphere |
| 4 | 0.159 | 0.095 | air |  |
| 5 | -0.159 | 0.036 | 1.5679 / 34.6 | element 3 |
| 6 | -0.301477 | 0.005 | air | asphere |
| 7 | -1.3606 | 0.092 | 1.4914 / 57.8 | element 4 |
| 8 | -0.2291 | 0.7913689 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | 0.0633 | -1.0446E+00 |
| 6 | 0.0633 | 1.0446E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: the formula itself is missing in the text (it was a picture). Used, as in other patents
  of this company: x = C0 y² / (1 + sqrt(1 - ε C0² y²)) + C1 y² + C2 y⁴, with K = ε - 1. The focal
  length and the sharpness on the axis agree with this; with an ordinary eccentricity (K = -ε²) the
  picture would be ten times less sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
