# Camera lens, 2 elements, 6.3 mm, f/2.85

- lens: US5835288A/embodiment-2
- source: US5835288A
- example: Table 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.3
- f_number: 2.85
- half_field_deg: 31.6
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 2 elements and
2 aspheric surfaces. The focal length is 6.3 mm at f/2.85, with a half field of 31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, the front of the filter.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.917 | 5.2 | 1.49217 / 57.3 | element 1, asphere |
| 2 | -12.663 | 0.2 | air | asphere |
| 3 | 7.318 | 2 | 1.55156 / 45.2 | element 2 |
| 4 | -7.149 | 0 | air |  |
| 5 | infinity | 4.9 | 1.51825 / 63.8 | low-pass filter |
| 6 | infinity | 4.43773 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.39038E-05 | 1.48489E-07 | 4.86042E-13 | -8.10574E-15 |
| 2 | 0 | 1.67657E-03 | -1.65772E-08 | -3.15901E-12 | -4.33388E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3 | mm | 0.0252 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the stop is between the second lens and the low-pass filter, or on the front of
  the filter. No distance is printed, so the front of the filter is used.
- The printed back focus of 7.65 mm is that without the filter: the image distance behind the filter
  plus 4.9 / 1.51825 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
