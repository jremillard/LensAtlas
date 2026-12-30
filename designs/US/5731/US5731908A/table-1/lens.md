# Anamorphic camera lens with two cylindrical faces, 49.6 and 56.6 mm, f/2

- lens: US5731908A/table-1
- source: US5731908A
- example: Tables 1 to 3 in text.md
- type: camera lens, anamorphic
- elements: 8
- surfaces: sphere, even asphere, toroid or cylinder
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.592
- f_number: 2
- half_field_deg: 25.21
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung that makes the picture 1.14 times larger in one direction than in the
other. Two lenses beside the diaphragm have a cylindrical face: one concave, one convex. Both
directions focus in the same plane. Turned by 90 degrees, the lens stretches the other side of the
picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. The terms of the aspheric
  table for surfaces 7 and 10 are for the YZ plane, with r = y.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.21 degrees.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 33.875 | 5.66 | 1.63854 / 55.45 | element 1 |
| 2 | sphere | infinity | 0.1 | air |  |
| 3 | sphere | 24.701 | 5.13 | 1.72342 / 37.99 | element 2, asphere |
| 4 | sphere | 49.004 | 1.05 | air |  |
| 5 | sphere | 206.902 | 0.8 | 1.69895 / 30.05 | element 3 |
| 6 | sphere | 18.344 | 3.83 | air |  |
| 7 | toroid | y: -33.327, x: infinity | 10 | 1.48749 / 70.44 | element 4, asphere |
| 8 | sphere | infinity | 1 | air |  |
| 9 | sphere | infinity | 1 | air | stop |
| 10 | toroid | y: 30.417, x: infinity | 2.87 | 1.48749 / 70.44 | element 5, asphere |
| 11 | sphere | infinity | 3.5 | air |  |
| 12 | sphere | -21.665 | 2.88 | 1.74077 / 27.76 | element 6 |
| 13 | sphere | 188.959 | 5.16 | 1.7859 / 43.73 | element 7 |
| 14 | sphere | -25.592 | 0.3 | air | asphere |
| 15 | sphere | 88.531 | 2.13 | 1.8061 / 40.73 | element 8 |
| 16 | sphere | -142.185 | 35 | air |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.80752401 | -5.8878742E-06 | -2.1706187E-08 | 5.7193357E-11 | -3.63201E-13 |
| 7 | 0.0052751711 | 3.563736E-05 | -3.5902128E-07 | 4.7630387E-09 | -2.5231791E-11 |
| 10 | -0.0065898902 | -3.6182355E-05 | 5.91662E-07 | -8.665717E-09 | 4.4229085E-11 |
| 14 | 0.27023844 | 3.5721352E-06 | -2.1358901E-08 | 3.7875808E-10 | -1.5121478E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.592 | mm | 0.198 | printed | Tables 1 to 3 in text.md |
| bf | paraxial focus from the last surface |  | 35 | mm | 0.12 | printed | Tables 1 to 3 in text.md |
| f_x | focal length in the section where the two faces are flat | x direction | 56.55 | mm | 0.2 | printed | Table 1 in text.md |
| bf_x | paraxial focus from the last surface, x direction |  | 35 | mm | 0.12 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the half angles of view as 50.42 degrees (y) and 42.26 degrees (x). For a 50 mm
  lens on small film these are the full angles, so the halves are used: 25.21 and 21.13.
- The patent names the two directions Y and Z; here they are y and x.
- Table 3 prints the aspheric terms of "the 15th surface". On surface 15 they give a focus error of
  2 mm along the axis at f/2. On surface 14 the rays meet within 0.03 mm in x and 0.15 mm in y, and
  no other surface comes near that. So they are on surface 14 here.
- Surfaces 7 and 10 are cylinders; their aspheric terms are for the y direction, with r = y.
- The table was read by an AI from the text of the patent and traced before it was taken.
