# Zoom lens, 10 elements, 3.925 to 38.906 mm, f/1.65 to 2.231

- lens: US5583698A/table-23
- source: US5583698A
- example: Table 23 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 3.925 to 38.906
- f_number: 1.65 to 2.231
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Aspherical zoom lens". It
has 10 elements and 4 aspheric surfaces. The focal length is 3.925 to 38.906 mm at f/1.65 to 2.231.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d10 | d12 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.925 | 2000 | 1.65 | 0.7 | 13.548 | 4.742 | 1.008 | 1.964202 |
| 2 | 20.429 | 2000 | 1.978 | 9.346 | 4.902 | 1.661 | 4.089 | 1.966928 |
| 3 | 38.906 | 2000 | 2.231 | 11.771 | 2.478 | 3.978 | 1.772 | 2.010186 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.53 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 13.759 | 5 | 1.60602 / 57.4 | element 2 |
| 3 | 349.589 | 0.1 | air | asphere |
| 4 | 15.711 | 2.8 | 1.60738 / 56.9 | element 3 |
| 5 | 72.893 | d5 | air |  |
| 6 | 21.082 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 4.444 | 2.3 | air |  |
| 8 | -5.566 | 0.7 | 1.66547 / 55.2 | element 5 |
| 9 | 5.566 | 2 | 1.79925 / 24.5 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | 12.414 | 1.65 | 1.5145 / 63.1 | element 7, asphere |
| 12 | infinity | d12 | air | asphere |
| 13 | -27.781 | 0.6 | 1.84666 / 23.9 | element 8 |
| 14 | 23.388 | 2.3 | 1.5145 / 63.1 | element 9 |
| 15 | -13.163 | 0.1 | air | asphere |
| 16 | 16.664 | 3.3 | 1.48749 / 70.2 | element 10 |
| 17 | -9.105 | d17 | air |  |
| 18 | infinity | 12 | 1.58913 / 61 | plate |
| 19 | infinity | 3.7 | 1.51633 / 64.1 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.54985E-07 | 2.44422E-09 | -1.35287E-10 | 7.01835E-13 |
| 11 | 0.273356 | 1.67999E-04 | -2.38384E-07 | -6.98826E-07 | 1.68621E-08 |
| 12 | 0 | 5.30255E-04 | -8.79581E-06 | -2.57522E-07 | 3.82254E-09 |
| 15 | -2.60011 | 1.64105E-04 | 8.86819E-06 | 3.66126E-08 | 1.63074E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.925 | mm | 0.0157 | printed | Table 23 in text.md |
| f_2 | focal length | position 2 | 20.429 | mm | 0.41 | printed | Table 23 in text.md |
| f_3 | focal length | position 3 | 38.906 | mm | 0.156 | printed | Table 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle focal length is printed as 20.429, the value of table 9; from the distances it follows
  as 20.08. The image stays in place, so the distances are right. `f_2` is doubtful.
- The zoom distances are those for an object at 2 m.
- The table was read by an AI from the text of the patent and traced before it was taken.
