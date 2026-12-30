# Camera lens, 3 elements, 35.7 mm, f/3.64

- lens: US4930881A/second-imaging-lens
- source: US4930881A
- example: The second imaging lens in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.7
- f_number: 3.64
- half_field_deg: 31.15
- wavelength_um: 0.5876
- reading: AI

## Description

The shorter of the two lenses of a compact camera by Olympus with two focal lengths. Mirrors behind
the lenses lead the light of one or the other to the film. It has three elements. The focal length
is 35.7 mm at f/3.64.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3331 | 3.3746 | 1.83481 / 42.72 | element 1 |
| 2 | 19.8873 | 1.04 | air |  |
| 3 | -43.6904 | 0.8 | 1.5837 / 35.29 | element 2 |
| 4 | 8.7385 | 1.477 | air | asphere |
| 5 | 16.7492 | 2.7 | 1.49216 / 57.5 | element 3 |
| 6 | -17.711 | 1.04 | air |  |
| 7 | infinity | 27.69026 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -8.7526E-06 | -1.7594E-06 | 9.2478E-08 | -2.888E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.7 | mm | 0.143 | printed | The second imaging lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints P = 1, which means K = 0 here: the base surface is a sphere.
- The table was read by an AI from the text of the patent and traced before it was taken.
