# Camera lens, 3 elements, 100 mm, f/2.85

- lens: US5615051A/embodiment-5
- source: US5615051A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.85
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Bright triplet". It has 3 elements and 3
aspheric surfaces. The focal length is 100 mm at f/2.85, with a half field of 31.4 degrees.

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
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.616 | 12.11 | 1.729 / 54.68 | element 1, asphere |
| 2 | 69.08 | 2.19 | air |  |
| 3 | 1675.485 | 2.3 | 1.688 / 31.08 | element 2 |
| 4 | 28.218 | 5.3 | air | asphere |
| 5 | 389.194 | 9 | 1.834 / 42.72 | element 3 |
| 6 | -72.298 | 3.13 | air | asphere |
| 7 | infinity | 71.451 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.5185E-07 | 3.6336E-09 | -5.4247E-12 | 1.5291E-14 |
| 4 | 0 | 9.1622E-06 | 4.4869E-08 | -1.2925E-10 | 5.1103E-13 |
| 6 | 0 | -2.7618E-06 | -9.1445E-09 | 1.8166E-11 | -1.0975E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 5 in text.md |
| bf | paraxial focus from the last surface |  | 71.451 | mm | 0.5 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
