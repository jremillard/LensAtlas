# Camera lens, 5 elements, 100 mm, f/2.9

- lens: US5546236A/embodiment-11
- source: US5546236A
- example: Embodiment 11 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system". It
has 5 elements and 1 aspheric surface. The focal length is 100 mm at f/2.9, with a half field of
32.2 degrees.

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
- Half field: 32.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.219 | 10.17 | 1.7725 / 49.66 | element 1 |
| 2 | 89.647 | 2.07 | air |  |
| 3 | 284.981 | 2.96 | 1.64769 / 33.8 | element 2 |
| 4 | 22.683 | 1.7 | air | asphere |
| 5 | 30.833 | 4.04 | 1.8044 / 39.58 | element 3 |
| 6 | 41.986 | 6.52 | air |  |
| 7 | infinity | 0.26 | air | stop |
| 8 | 145.211 | 4.87 | 1.7725 / 49.66 | element 4 |
| 9 | -91.624 | 17.71 | 1.71736 / 29.51 | element 5 |
| 10 | -247.653 | 60.88 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.0967 | 2.5938E-06 | -6.0442E-09 | 4.3368E-11 | -6.2848E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 11 in text.md |
| bf | paraxial focus from the last surface of the table |  | 60.88 | mm | 0.6 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints P = 1 + K.
- The text leaves out the name A_8 before 0.43368 x 10^-10.
- The table was read by an AI from the text of the patent and traced before it was taken.
