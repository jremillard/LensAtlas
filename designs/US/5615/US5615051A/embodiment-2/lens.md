# Camera lens, 3 elements, 100 mm, f/2.9

- lens: US5615051A/embodiment-2
- source: US5615051A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Bright triplet". It has 3 elements and 2
aspheric surfaces. The focal length is 100 mm at f/2.9, with a half field of 30.6 degrees.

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
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.673 | 10.8 | 1.729 / 54.68 | element 1 |
| 2 | 137.069 | 3.37 | air | asphere |
| 3 | 539.632 | 2.26 | 1.688 / 31.08 | element 2 |
| 4 | 24.365 | 7.47 | air |  |
| 5 | 156.184 | 6.71 | 1.806 / 40.95 | element 3, asphere |
| 6 | -94.716 | 3.08 | air |  |
| 7 | infinity | 70.738 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 3.7324E-06 | -4.1589E-09 | 7.6349E-12 | -4.7762E-15 |
| 5 | 0 | 3.4557E-06 | -4.088E-09 | 2.7779E-11 | -5.5337E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 70.738 | mm | 0.5 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
