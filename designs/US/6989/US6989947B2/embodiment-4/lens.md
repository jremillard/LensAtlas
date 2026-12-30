# Camera lens, 3 elements, 1 mm, f/3.4

- lens: US6989947B2/embodiment-4
- source: US6989947B2
- example: Embodiment 4, table 4 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Milestone for phones and computers, from the patent "Imaging lens". Three
plastic lenses with six aspheric faces. The stop stands behind the first lens. The second is bent
towards it, and the third corrects the edge of the picture.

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
- Field: image heights up to 0.62.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.348 | 0.3062 | 1.525 / 56.2 | element 1, asphere |
| 2 | 0.578 | 0.0346 | air | asphere |
| 3 | infinity | 0.0603 | air | stop |
| 4 | -0.33 | 0.2784 | 1.525 / 56.2 | element 2, asphere |
| 5 | -0.275 | 0.0139 | air | asphere |
| 6 | 2.884 | 0.2171 | 1.525 / 56.2 | element 3, asphere |
| 7 | 1.063 | 0.251 | air | asphere |
| 8 | infinity | 0.1392 | 1.5 | filter |
| 9 | infinity | 0.1 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.3613 | -5.624E-01 | 4.831E+00 | 5.968E+00 | 1.229E+02 |
| 2 | 8.597 | 9.734E-01 | 1.265E+01 | 2.723E+03 | -6.973E+04 |
| 4 | 0.6578 | 3.746E+00 | -7.606E+02 | 6.339E+04 | -1.482E+06 |
| 5 | -0.2619 | 7.677E+00 | -1.595E+00 | 1.046E+02 | 2.072E+03 |
| 6 | 27.6 | -8.532E-02 | 1.128E+00 | 9.013E+00 | -2.156E+01 |
| 7 | -69.57 | -3.844E+00 | 1.262E+01 | -3.305E+01 | 1.039E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4, table 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.1 | mm | 0.006 | printed | Embodiment 4, table 4 in text.md |
| f_L1 | focal length of lens 1 |  | 1.14 | mm | 0.005 | printed | description of embodiment 4 in text.md |
| f_L2 | focal length of lens 2 |  | 1.14 | mm | 0.00773 | printed | description of embodiment 4 in text.md |
| f_L3 | focal length of lens 3 |  | -3.34 | mm | 0.0134 | printed | description of embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The full picture height of 0.62 mm is told in the description of the curves.
- The table is scaled to a focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
