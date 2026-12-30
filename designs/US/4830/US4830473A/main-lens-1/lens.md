# Camera lens, 4 elements, 35 mm, f/2.6

- lens: US4830473A/main-lens-1
- source: US4830473A
- example: Main lens I (Table 1) in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.6
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Rear conversion lens system". It
has 4 elements and 1 aspheric surface. The focal length is 35 mm at f/2.6, with a half field of 31.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.965 | 4.5 | 1.6968 / 56.47 | element 1 |
| 2 | 24.785 | 1.8 | air |  |
| 3 | -35.651 | 1.2 | 1.64769 / 33.88 | element 2 |
| 4 | 11.098 | 1.1 | air |  |
| 5 | 19.423 | 4 | 1.7725 / 49.77 | element 3 |
| 6 | -19.423 | 0.15 | air |  |
| 7 | -28.159 | 1.3 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -91.526 | 1.3 | air |  |
| 9 | infinity | 25.05345 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -1.2491E-05 | -4.2177E-08 | 1.1229E-08 | 4.4337E-13 | -8.5153E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | Main lens I (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed.
- The aspheric terms have the powers 2 to 12; the first is zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
