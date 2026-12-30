# Camera lens, 3 elements, 5.62 mm, f/2.05

- lens: US6639738B2/example-3
- source: US6639738B2
- example: Example 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.62
- f_number: 2.05
- half_field_deg: 40
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 5.62 mm at f/2.05, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.748 | 1.6 | 1.49217 / 57.3 | element 1, asphere |
| 2 | 5.475 | 1.1 | air | asphere |
| 3 | 15.237 | 2.7 | 1.49217 / 57.3 | element 2, asphere |
| 4 | -5.524 | 0.2 | air | asphere |
| 5 | 15.237 | 2.7 | 1.49217 / 57.3 | element 3, asphere |
| 6 | -5.524 | 4 | air | asphere |
| 7 | infinity | 1 | 1.51825 / 63.8 | filter |
| 8 | infinity | 3.629542 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.491421E-04 | 8.891758E-07 | -2.265144E-10 | 2.292715E-12 |
| 2 | 0 | 3.796533E-03 | -3.1582E-07 | -1.899757E-10 | -6.627839E-13 |
| 3 | 0 | -7.216721E-04 | -7.96463E-07 | -3.483494E-10 | -7.089969E-13 |
| 4 | 0 | -4.793157E-05 | 1.0961E-06 | 1.800984E-10 | -7.936574E-13 |
| 5 | 0 | -7.216721E-04 | -7.96463E-07 | -3.483494E-10 | -7.089969E-13 |
| 6 | 0 | -4.793157E-05 | 1.0961E-06 | 1.800984E-10 | -7.936574E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.62 | mm | 0.06744 | printed | Example 3 in text.md |
| bf | paraxial focus from surface 6 without the filter |  | 8.26 | mm | 0.07 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the stop right behind the third lens and prints no distance.
- The table gives a focal length of 5.647 mm and a back focus of 8.288 mm without the filter; the
  patent prints 5.62 and 8.26. No single changed digit explains the small difference.
- The printed back focus is that without the filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
