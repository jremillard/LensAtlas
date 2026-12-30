# Zoom lens for a copying machine, 5 elements, 209.7 to 185.5 mm, f/7 to 6.4

- lens: US5600489A/embodiment-8
- source: US5600489A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 209.7 to 185.5
- f_number: 7 to 6.4
- half_field_deg: not given
- magnification: -1 to -2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a copying machine by Minolta. It makes copies from half size to double size while
the original and the copy stay where they are: the front and the rear element move against the
middle group, and the whole lens moves along. It has 5 elements and 1 aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d9 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 209.7 | 7 | not given | 410.8141 | -1 | 1.916 | 4.058 | 393.7182 |
| 2 | 185.5 | 6.4 | not given | 535.5516 | -0.5 | 15.244 | 17.917 | 241.8334 |
| 3 | 185.5 | 6.4 | not given | 257.9588 | -2 | 14.998 | 18.187 | 519.3996 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -129.82 | 3.8 | 1.5407 / 47.2 | element 1 |
| 2 | -468.78 | d2 | air |  |
| 3 | 45.94 | 8.3 | 1.7130 / 53.9 | element 2, asphere |
| 4 | 96.84 | 6.3 | air |  |
| 5 | -2124.5 | 3.1 | 1.5927 / 35.5 | element 3 |
| 6 | 42.19 | 4.7 | air |  |
| 7 | infinity | 0.9 | air | stop |
| 8 | 74.66 | 4.3 | 1.7725 / 49.8 | element 4 |
| 9 | -152.41 | d9 | air |  |
| 10 | 183.22 | 5 | 1.5168 / 64.2 | element 5 |
| 11 | 88.72 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.161E-07 | 1.153E-12 | -3.057E-13 | -2.886E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 209.7 | mm | 0.44037 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 185.5 | mm | 0.38955 | printed | Table 9 in text.md |
| f_3 | focal length | position 3 | 185.5 | mm | 0.38955 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three positions are for magnifications of -1, -0.5 (reduction) and -2 (enlargement). The
  patent prints them but no object distance. The object distance and the last thickness are
  calculated from them. The distance from original to copy is then 846.91, 846.95 and 846.94 mm, and
  the patent says that it stays constant. This proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
