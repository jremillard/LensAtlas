# Camera lens, 3 elements, 100 mm, f/2.75

- lens: US5615051A/embodiment-1
- source: US5615051A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.75
- half_field_deg: 32.05
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Bright triplet". It has 3 elements and 2
aspheric surfaces. The focal length is 100 mm at f/2.75, with a half field of 32.05 degrees.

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
- Half field: 32.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.095 | 11.18 | 1.734 / 51.49 | element 1, asphere |
| 2 | 101.134 | 3.97 | air |  |
| 3 | -104.475 | 2.34 | 1.689 / 31.08 | element 2 |
| 4 | 29.779 | 4.03 | air | asphere |
| 5 | 80.68 | 8.31 | 1.799 / 42.24 | element 3 |
| 6 | -74.724 | 3.19 | air |  |
| 7 | infinity | 75.681 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.6605E-07 | 8.3626E-10 | -4.7666E-12 | 9.8514E-15 |
| 4 | 0 | -2.2066E-06 | -3.244E-09 | 4.598E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 75.681 | mm | 0.5 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table labels surface 3 with r_4. The order of the surfaces shows what is meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
