# Copying lens with three lenses, one with changing index

- lens: US6141084A/example-1
- source: US6141084A
- example: Example 1 (Table 1), in text.md
- type: copying lens
- elements: 3
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 1
- object: infinity
- f_number: 7.5
- half_field_deg: 19.3
- wavelength_um: 0.5876
- reading: AI

## Description

For a copying machine at natural size. The glass of the middle lens changes its index along the
axis, which lets three lenses do the work of more. By Fuji Photo Optical (Fujinon).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.42 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.124 | 5 | 1.8044 / 39.6 |  |
| 2 | -80.592 | 1.36 | air |  |
| 3 | -54.069 | 2.9 | gradient |  |
| 4 | 58.133 | 4.84 | air |  |
| 5 | -40.99 | 8.05 | 1.7550 / 52.3 |  |
| 6 | -34.319 | 165.335 | air |  |

Materials are index / Abbe number.

n(z) = sum of N0j z^j, with z the distance from surface 3.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| gradient | 0.5876 | N00 | 1.698577 |
| gradient | 0.5876 | N01 | -0.010373963 |
| gradient | 0.5876 | N02 | 0.0011673246 |
| gradient | 0.5876 | N03 | 2.1185719e-05 |
| gradient | 0.5876 | N04 | -3.7710792e-05 |
| gradient | 0.5876 | N05 | 2.9012435e-06 |
| gradient | 0.5876 | N06 | 4.5766559e-08 |
| gradient | 0.5876 | N07 | -3.8148513e-08 |
| gradient | 0.5876 | N08 | 4.9605571e-08 |
| gradient | 0.5876 | N09 | 1.8305983e-09 |
| gradient | 0.5876 | N0,10 | -1.3931021e-09 |
| gradient | 0.5876 | N0,11 | -1.15307e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 170 | mm | 1.3 | printed | header of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the middle lens changes along the axis. The patent gives it as a sum of powers of z,
  counted from a point 7.3 in front of the lens. Here the same curve is written with z counted from
  surface 3. It falls from 1.6986 at the front to 1.6769 at the back.
- The patent gives the focal length without decimals. The table gives 169.6.
- In use a glass plate 3.90 thick lies in front of the lens and one 1.90 thick behind it (both
  1.5225 / 59.5). Their places are not printed, so they are left out.
- The lens copies at about natural size. The distances are not printed. The last thickness is the
  focus for a far object.
- The Abbe number of the middle lens changes too. Its formula is only in a drawing.
- Stop: the text says that it is between the second and the third lens, without a distance. The
  middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
