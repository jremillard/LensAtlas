# Camera lens, 3 elements, 100 mm, f/5.5

- lens: US5754347A/embodiment-7
- source: US5754347A
- example: Embodiment 7 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.5
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 3
elements and 1 aspheric surface. The focal length is 100 mm at f/5.5, with a half field of 33.3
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
- Half field: 33.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.7278 | 10.7959 | 1.49241 / 57.66 | element 1 |
| 2 | 60.2199 | 2.3604 | air | asphere |
| 3 | -117.9874 | 3.8071 | 1.58423 / 30.49 | element 2 |
| 4 | 18.9926 | 3.6847 | air |  |
| 5 | 34.8083 | 6.8565 | 1.58423 / 30.49 | element 3 |
| 6 | -66.4539 | 0.7614 | air |  |
| 7 | infinity | 77.29855 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.8946E-06 | -5.1535E-08 | 6.8689E-10 | -4.8895E-12 | 1.1765E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 7 in text.md |
| f3_over_f | focal length of element 3 divided by that of the lens |  | 0.4 |  | 0.006 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
