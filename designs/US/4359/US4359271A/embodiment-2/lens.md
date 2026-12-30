# Camera lens, 4 elements, 1 mm, f/4.5

- lens: US4359271A/embodiment-2
- source: US4359271A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A very short lens for compact 35 mm cameras by Olympus. The negative rear lens with two aspheric
surfaces makes the whole lens shorter than its focal length. It has four elements. The focal length
is 1 mm at f/4.5, with a half field of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0382 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.23644 | 0.09714 | 1.56384 / 60.69 | element 1 |
| 2 | 0.98478 | 0.01463 | air |  |
| 3 | -1.86238 | 0.03588 | 1.80518 / 25.43 | element 2 |
| 4 | 0.79961 | 0.0764 | air |  |
| 5 | 0.69927 | 0.1085 | 1.66755 / 41.93 | element 3 |
| 6 | -0.89227 | 0.09165 | air |  |
| 7 | -0.17861 | 0.0594 | 1.72916 / 54.68 | element 4, asphere |
| 8 | -0.3472 | 0.4655188 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -6.0531E+00 | -9.2123E+01 | -5.7675E+02 | -4.9484E+03 |
| 8 | 0 | -3.0154E+00 | -6.4991E+00 | -2.1429E+02 | -8.9739E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it stands between the second and the third lens, without a distance.
- Aspheric terms A, B, C, D are those of the 4th, 6th, 8th and 10th power (formula 7 of the patent
  is an image; the rays on the axis are sharp with this reading).
- The table was read by an AI from the text of the patent and traced before it was taken.
