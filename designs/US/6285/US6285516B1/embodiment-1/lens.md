# Camera lens, 6 elements, 7.95 mm, f/2.8

- lens: US6285516B1/embodiment-1
- source: US6285516B1
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.95
- f_number: 2.8
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Photographic lens for electronic
still camera". It has 6 elements and 4 aspheric surfaces. The focal length is 7.95 mm at f/2.8, with
a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.4864 | 0.5 | 1.64769 / 33.8 | element 1, asphere |
| 2 | 4.0938 | 0.3517 | air | asphere |
| 3 | 6.1789 | 1.87989 | 1.83481 / 42.7 | element 2 |
| 4 | -4.9052 | 0.6 | air |  |
| 5 | infinity | 2.42869 | air | stop |
| 6 | -5.5 | 1.31871 | 1.8061 / 40.7 | element 3, asphere |
| 7 | -3.7203 | 0.50022 | air | asphere |
| 8 | -4.4947 | 0.5 | 1.84666 / 23.8 | element 4 |
| 9 | 14.491 | 0.22442 | air |  |
| 10 | 28.5709 | 3.01767 | 1.83481 / 42.7 | element 5 |
| 11 | -5.3613 | 4.80471 | air |  |
| 12 | infinity | 1.78 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | -0.04286099 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.0028795 | -3.481394E-03 | 1.482759E-04 | -6.354846E-05 | 3.554606E-06 |
| 2 | -0.5068076 | -5.366969E-06 | 4.633233E-04 | -1.581623E-04 | 1.310622E-05 |
| 6 | -1.0995583 | 2.504798E-03 | 9.335844E-04 | -1.41418E-04 | 2.781313E-06 |
| 7 | -0.5982787 | 3.480994E-03 | 3.135343E-04 | 3.232037E-05 | -7.154822E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.95 | mm | 0.0318 | printed | Embodiment 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
