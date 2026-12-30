# Zoom lens for a copying machine, 6 elements, 210.1 to 185.5 mm, f/7.1 to 6.4

- lens: US5600489A/embodiment-5
- source: US5600489A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 210.1 to 185.5
- f_number: 7.1 to 6.4
- half_field_deg: not given
- magnification: -1 to -2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a copying machine by Minolta. It makes copies from half size to double size while
the original and the copy stay where they are: the front and the rear element move against the
middle group, and the whole lens moves along. It has 6 elements and 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 210.1 | 7.1 | not given | 415.3242 | -1 | 0.549 | 7.522 | 384.4636 |
| 2 | 185.5 | 6.4 | not given | 540.4727 | -0.5 | 11.072 | 19.843 | 236.4855 |
| 3 | 185.5 | 6.4 | not given | 262.4177 | -2 | 11 | 20 | 514.4526 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -110.49 | 3.6 | 1.5407 / 47.2 | element 1, asphere |
| 2 | -748.67 | d2 | air |  |
| 3 | 55.95 | 5.5 | 1.7425 / 52.5 | element 2 |
| 4 | 121.21 | 0.3 | air |  |
| 5 | 55.84 | 5 | 1.7130 / 53.9 | element 3 |
| 6 | 97.4 | 3.7 | air |  |
| 7 | 507.12 | 3 | 1.5927 / 35.5 | element 4 |
| 8 | 38.87 | 9.6 | air |  |
| 9 | 95.5 | 5.8 | 1.7725 / 49.8 | element 5 |
| 10 | -238.66 | 0 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 358.85 | 3.5 | 1.5174 / 52.2 | element 6 |
| 13 | 129.62 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.632E-07 | -1.216E-10 | 7.421E-17 | -2.79E-22 |
| 13 | 0 | 3.662E-07 | -2.303E-10 | -8.562E-17 | -3.911E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 210.1 | mm | 0.44121 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 185.5 | mm | 0.38955 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 185.5 | mm | 0.38955 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `f_1`: the table gives 209.47, the patent prints 210.1, the same as for embodiment 6. The distance
  from original to copy is the same at all three magnifications (847.87), so the table is right.
- The three positions are for magnifications of -1, -0.5 (reduction) and -2 (enlargement). The
  patent prints them but no object distance. The object distance and the last thickness are
  calculated from them. The distance from original to copy is then 847.86, 847.87 and 847.87 mm, and
  the patent says that it stays constant. This proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
