# Camera lens, 2 elements, 3.8 mm, f/2.85

- lens: US6992841B2/example-4
- source: US6992841B2
- example: Example 4 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.85
- half_field_deg: 31.05
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 2 elements and 4
aspheric surfaces. The focal length is 3.8 mm at f/2.85, with a half field of 31.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.974147 | 0.9 | 1.52692 / 56.2 | element 1, asphere |
| 2 | 1.43261 | 0.1 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | -1.87174 | 1.45 | 1.52692 / 56.2 | element 2, asphere |
| 5 | -1.79543 | 0 | air | asphere |
| 6 | infinity | 0.4 | 1.51825 / 64.2 | plate |
| 7 | infinity | 1.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0.1896112 | -1.116567E-02 | -5.939006E-03 |
| 2 | 3.962633 | -3.498629E-02 | 1.206361E-01 |
| 4 | 1.686719 | -1.512277E-01 | -9.503996E-01 |
| 5 | 0.9752553 | 5.958662E-03 | -1.461578E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.55 | mm | 0.03 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the curvatures; the radii here are calculated from them.
- The table was read by an AI from the text of the patent and traced before it was taken.
