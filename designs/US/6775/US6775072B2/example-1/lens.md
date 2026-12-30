# Camera lens, 4 elements, 1 mm, f/5.6

- lens: US6775072B2/example-1
- source: US6775072B2
- example: Example 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 30.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single-focus lens". It has 4 elements
and 4 aspheric surfaces. The focal length is 1 mm at f/5.6, with a half field of 30.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.3891 | 0.278 | 1.58362 / 30.2 | element 1, asphere |
| 2 | -0.4371 | 0.361 | air | asphere |
| 3 | infinity | 0.071 | air | stop |
| 4 | 56.8708 | 0.627 | 1.497 / 81.6 | element 2 |
| 5 | -0.5918 | 0.179 | air |  |
| 6 | -1.8076 | 0.269 | 1.58362 / 30.2 | element 3, asphere |
| 7 | -2.6742 | 0.695 | air | asphere |
| 8 | infinity | 0.098 | 1.5168 / 64.2 | element 4 |
| 9 | infinity | 0.001615532 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.9169 | 1.4356E+00 | -2.6572E+00 | 2.2752E+00 | 2.615E+01 |
| 2 | -1.1022 | 8.857E-01 | -1.573E+00 | -1.611E+01 | 1.1455E+02 |
| 6 | -3.203 | 1.697E+00 | -7.9263E+00 | 2.4798E+01 | -1.5844E+02 |
| 7 | -0.9055 | 2.351E+00 | -3.186E+00 | 9.3429E+00 | 2.0551E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are divided by the focal length, as in the patent.
- The K of the patent is 1 for a sphere (its equation has 1 - K C² h²). The table here gives K - 1.
- The stop stands 0.361 behind the first lens. It is entered as surface 3, so the numbers of the
  later surfaces are one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
