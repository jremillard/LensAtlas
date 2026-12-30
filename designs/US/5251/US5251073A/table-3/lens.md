# Wide-angle lens, 6 elements, 1.846 mm, f/2

- lens: US5251073A/table-3
- source: US5251073A
- example: TABLE III in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.846
- f_number: 2
- half_field_deg: 74
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Schneider for CCD cameras in image processing. It sees 148 degrees at f/2, with
aspheric surfaces that hold the edges bright and sharp. It has 6 elements. The focal length is 1.846
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 74 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 226.231 | 2.6 | 1.7847 / 25.76 | element 1, asphere |
| 2 | 43.6 | 1.2 | 1.8032 / 46.38 | element 2 |
| 3 | 3.49 | 5.48 | air |  |
| 4 | infinity | 3.13 | air | stop |
| 5 | 8.766 | 5.63 | 1.8042 / 46.5 | element 3 |
| 6 | -4.097 | 1.15 | 1.9176 / 21.51 | element 4 |
| 7 | 27.65 | 0.08 | air |  |
| 8 | 11.004 | 3.29 | 1.7433 / 49.2 | element 5, asphere |
| 9 | -8.212 | 0.03 | air |  |
| 10 | 10.765 | 3.32 | 1.7292 / 54.7 | element 6 |
| 11 | -25.66 | 3.236957 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.10441E-04 | -1.79084E-06 | 7.10398E-09 |
| 8 | 0 | -1.68858E-03 | 2.44339E-05 | -6.39913E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.846 | mm | 0.00738 | printed | TABLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light is stopped at surface 4, the diaphragm "approximately in the center" of the large air
  space.
- The printed focal length is 0.3 percent shorter than the calculated one; it may belong to another
  wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
