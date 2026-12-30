# Camera lens, 4 elements, 4.78 mm, f/3

- lens: US7095570B2/embodiment-2
- source: US7095570B2
- example: Embodiment 2, numerical data 2 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 3
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Imaging optical system and electronic
apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal length is 4.78 mm at
f/3, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.73 | 0.5 | 1.5839 / 30.2 | element 1, asphere |
| 2 | -18.73 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.27 | 1.2 | 1.5256 / 56.4 | element 2, asphere |
| 5 | -4.91 | 1.21 | air | asphere |
| 6 | -0.63 | 0.5 | 1.5839 / 30.2 | element 3, asphere |
| 7 | -1.09 | 0.05 | air | asphere |
| 8 | 3.27 | 1.95 | 1.5256 / 56.4 | element 4, asphere |
| 9 | 59.09 | 1.51 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 4.0464 | -9.6372E-03 | 7.2983E-03 |
| 2 | -1653.7 | -5.5816E-03 | 1.8873E-02 |
| 4 | 0.0042301 | 1.7901E-02 | -7.1867E-03 |
| 5 | 0 | -2.1804E-02 | -1.0665E-02 |
| 6 | -0.82163 | 1.8614E-01 | 7.3802E-03 |
| 7 | -1.1681 | 5.498E-02 | 1.0262E-02 |
| 8 | -7.5428 | -8.9832E-05 | -1.3689E-04 |
| 9 | -186170000000 | 9.4142E-03 | -1.2653E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | Embodiment 2, numerical data 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.51 | mm | 0.02868 | printed | Embodiment 2, numerical data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii are printed with two decimals, which leaves the focal length uncertain by up to 3
  percent. The table gives 4.83 mm, the patent prints 4.78 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
