# Camera lens, 4 elements, 4.5 mm, f/2.8

- lens: US7095570B2/embodiment-1
- source: US7095570B2
- example: Embodiment 1, numerical data 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Imaging optical system and electronic
apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal length is 4.5 mm at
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
| 1 | -8.51 | 0.5 | 1.5839 / 30.2 | element 1, asphere |
| 2 | -17.69 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.37 | 1.17 | 1.5256 / 56.4 | element 2, asphere |
| 5 | -6.34 | 1.27 | air | asphere |
| 6 | -0.62 | 0.5 | 1.5839 / 30.2 | element 3, asphere |
| 7 | -1.06 | 0.05 | air | asphere |
| 8 | 2.58 | 1.77 | 1.5256 / 56.4 | element 4, asphere |
| 9 | 74.34 | 1.65 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 4.0292 | -9.2382E-03 | 5.404E-03 | 0 |
| 2 | -1499.5 | -1.2681E-02 | 2.0121E-02 | -3.6133E-03 |
| 4 | -0.042426 | 1.6427E-02 | -5.8708E-03 | 0 |
| 5 | 0 | -1.7116E-02 | -7.9778E-03 | -2.4473E-03 |
| 6 | -0.85133 | 1.9064E-01 | -3.902E-04 | -1.5761E-03 |
| 7 | -1.0134 | 4.6367E-02 | 1.4527E-02 | -4.7445E-04 |
| 8 | -7.7917 | 4.3127E-03 | -5.2307E-04 | 0 |
| 9 | -186170000000 | 8.9152E-03 | -1.1493E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.018 | printed | Embodiment 1, numerical data 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.65 | mm | 0.027 | printed | Embodiment 1, numerical data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii are printed with two decimals, which leaves the focal length uncertain by up to 3
  percent. The table gives 4.57 mm, the patent prints 4.50 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
