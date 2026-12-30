# Camera lens, 4 elements, 4.69 mm, f/2.8

- lens: US7095570B2/embodiment-3
- source: US7095570B2
- example: Embodiment 3, numerical data 3 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.69
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Corporation from the patent "Imaging optical system and electronic
apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal length is 4.69 mm at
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
| 1 | -7.16 | 0.5 | 1.5839 / 30.2 | element 1, asphere |
| 2 | -18.96 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.69 | 1.15 | 1.5891 / 61.2 | element 2, asphere |
| 5 | -5.73 | 1.47 | air | asphere |
| 6 | -0.64 | 0.5 | 1.5839 / 30.2 | element 3, asphere |
| 7 | -1.09 | 0.05 | air | asphere |
| 8 | 2.85 | 1.73 | 1.5256 / 56.4 | element 4, asphere |
| 9 | 96.57 | 1.51 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 4.4604 | -1.0893E-02 | 7.9089E-03 |
| 2 | -1435 | -2.9077E-03 | 1.77E-02 |
| 4 | 0.063974 | 1.8395E-02 | -5.6187E-03 |
| 5 | 0 | -1.396E-02 | -7.9821E-03 |
| 6 | -0.83668 | 1.6135E-01 | 7.2167E-04 |
| 7 | -0.98826 | 4.4331E-02 | 9.9636E-03 |
| 8 | -8.4882 | 3.8781E-03 | -5.5494E-04 |
| 9 | -186170000000 | 9.7735E-03 | -1.2384E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.69 | mm | 0.0188 | printed | Embodiment 3, numerical data 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.51 | mm | 0.02814 | printed | Embodiment 3, numerical data 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The F-number is printed as 2.08. The condition value Fno/P = 1.17 of table 1 with the pixel pitch
  P = 2.4 micrometers gives 2.8, and only up to F/2.8 does the light come together; so 2.8 is used.
- The radii are printed with two decimals, which leaves the focal length uncertain by up to 3
  percent. The table gives 4.71 mm, the patent prints 4.69 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
