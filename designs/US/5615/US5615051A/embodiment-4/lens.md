# Camera lens, 3 elements, 100 mm, f/2.85

- lens: US5615051A/embodiment-4
- source: US5615051A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.85
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Bright triplet". It has 3 elements and 2
aspheric surfaces. The focal length is 100 mm at f/2.85, with a half field of 31.2 degrees.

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
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.38 | 10.46 | 1.729 / 54.68 | element 1 |
| 2 | 107.213 | 3.82 | air |  |
| 3 | -934.888 | 2.29 | 1.688 / 31.08 | element 2 |
| 4 | 27.593 | 6.83 | air | asphere |
| 5 | 154.353 | 8.74 | 1.834 / 42.72 | element 3 |
| 6 | -98.617 | 3.12 | air | asphere |
| 7 | infinity | 70.508 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 4.1536E-06 | 5.614E-09 | -4.8807E-12 |
| 6 | 0 | -1.9779E-06 | 9.8637E-10 | 5.4615E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 70.508 | mm | 0.5 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One aspheric term A_8 is labelled A_10 in the text. The order shows what is meant.
- The table was read by an AI from the text of the patent and traced before it was taken.
