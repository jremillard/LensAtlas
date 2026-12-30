# Camera lens, 3 elements, 100 mm, f/4.5

- lens: US5754347A/embodiment-5
- source: US5754347A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 3
elements and 1 aspheric surface. The focal length is 100 mm at f/4.5, with a half field of 32.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses P for 1 + K; its P is reduced by 1 here.
- All lengths are given for a focal length of 100.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.7105 | 11.2838 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 55.3359 | 2.6538 | air |  |
| 3 | -81.9208 | 3.7016 | 1.58423 / 30.49 | element 2 |
| 4 | 20.4114 | 2.5953 | air |  |
| 5 | 35.2038 | 6.3816 | 1.6727 / 32.1 | element 3 |
| 6 | -75.6366 | 0.7403 | air |  |
| 7 | infinity | 77.80489 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 9.1618E-07 | -1.6942E-08 | 1.775E-10 | -7.1674E-13 | 1.3661E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 5 in text.md |
| f3_over_f | focal length of element 3 divided by that of the lens |  | 0.37 |  | 0.006 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
