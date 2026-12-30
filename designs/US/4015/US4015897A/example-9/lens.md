# Camera lens, 4 elements, 1 mm, f/6.5

- lens: US4015897A/example-9
- source: US4015897A
- example: Example 9 in text.md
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
4 elements and 6 aspheric surfaces. The focal length is 1 mm at f/6.5, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.036 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.21395 | 0.094 | 1.491 / 57.8 | element 1, asphere |
| 2 | 1.0009 | 0.008 | air |  |
| 3 | 0.324992 | 0.041 | 1.584 / 31 | element 2, asphere |
| 4 | 0.161917 | 0.089 | air | asphere |
| 5 | -0.161917 | 0.041 | 1.584 / 31 | element 3, asphere |
| 6 | -0.324992 | 0.005 | air | asphere |
| 7 | -1.0009 | 0.094 | 1.491 / 57.8 | element 4 |
| 8 | -0.21395 | 0.7939209 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 |
|---|---|---|---|
| 1 | 0.07 | -6.8E-02 | 3.93E-01 |
| 3 | -0.068 | 1.9E-02 | -5.42E-01 |
| 4 | 0.143 | -9E-02 | 1.643E+00 |
| 5 | 0.143 | 9E-02 | -1.643E+00 |
| 6 | -0.068 | -1.9E-02 | 5.42E-01 |
| 8 | 0.07 | 6.8E-02 | -3.93E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Thickness t3 is printed as 0.409. Used: 0.041, the value of the mirror-image lens L2. With it the
  focal length is 1.001.
- Asphere: the formula itself is missing in the text (it was a picture). Used, as in other patents
  of this company: x = C0 y² / (1 + sqrt(1 - ε C0² y²)) + C1 y² + C2 y⁴, with K = ε - 1. The focal
  length and the sharpness on the axis agree with this; with an ordinary eccentricity (K = -ε²) the
  picture would be ten times less sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
