# Camera lens, 3 elements, 5.26 mm, f/2.05

- lens: US6639738B2/example-2
- source: US6639738B2
- example: Example 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.26
- f_number: 2.05
- half_field_deg: 34.6
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 3 elements and
2 aspheric surfaces. The focal length is 5.26 mm at f/2.05, with a half field of 34.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive index is at the e line (546.1 nm), the Abbe number as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses K for 1 + K; its K = 1 is a sphere as base.

## System

- Object at infinity.
- Stop: surface 6, the back of the third lens.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.016 | 0.6 | 1.83962 / 42.7 | element 1 |
| 2 | 4.81 | 0.6 | air |  |
| 3 | 7.045 | 3.6 | 1.83962 / 42.7 | element 2, asphere |
| 4 | -15.378 | 0.2 | air |  |
| 5 | 15.378 | 3.6 | 1.83962 / 42.7 | element 3 |
| 6 | -7.045 | 4 | air | asphere |
| 7 | infinity | 1 | 1.51825 / 63.8 | filter |
| 8 | infinity | 3.227585 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.367068E-04 | -7.986729E-09 | 1.720463E-12 | 2.941484E-15 |
| 6 | 0 | 8.367068E-04 | 7.986729E-09 | -1.720463E-12 | -2.941484E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.26 | mm | 0.06312 | printed | Example 2 in text.md |
| bf | paraxial focus from surface 6 without the filter |  | 7.95 | mm | 0.07 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop right behind the third lens and prints no distance.
- The table gives a focal length of 5.201 mm and a back focus of 7.886 mm without the filter; the
  patent prints 5.26 and 7.95. No single changed digit explains the small difference.
- The printed back focus is that without the filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
