# Camera lens, 4 elements, 4.65 mm, f/2.8

- lens: US7095570B2/embodiment-4
- source: US7095570B2
- example: Embodiment 4, numerical data 4 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Imaging optical system and electronic
apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal length is 4.65 mm at
f/2.8, with a half field of 33 degrees.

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
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.61 | 0.5 | 1.6889 / 31.1 | element 1, asphere |
| 2 | -27.14 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 3.02 | 1.15 | 1.5891 / 61.2 | element 2, asphere |
| 5 | -4.49 | 1.62 | air | asphere |
| 6 | -0.6 | 0.5 | 1.5839 / 30.2 | element 3, asphere |
| 7 | -1.05 | 0.05 | air | asphere |
| 8 | 2.52 | 1.58 | 1.5256 / 56.4 | element 4, asphere |
| 9 | 134.8 | 1.51 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 11.103 | -1.4213E-02 | 8.6552E-03 | 0 |
| 2 | -3397.4 | -8.9603E-04 | 1.6841E-02 | 0 |
| 4 | 0.10519 | 2.257E-02 | -7.7753E-03 | 0 |
| 5 | 0 | -1.3744E-02 | -8.1406E-03 | 0 |
| 6 | -0.88511 | 1.5727E-01 | -1.8466E-02 | 6.2187E-03 |
| 7 | -0.91798 | 3.3812E-02 | 1.2347E-02 | 1.8772E-04 |
| 8 | -9.0831 | 6.1655E-03 | -7.3921E-04 | 0 |
| 9 | -186170000000 | 1.1536E-02 | -1.3339E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | Embodiment 4, numerical data 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.51 | mm | 0.0279 | printed | Embodiment 4, numerical data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii are printed with two decimals, which leaves the focal length uncertain by up to 3
  percent. The table gives 4.68 mm, the patent prints 4.65 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
