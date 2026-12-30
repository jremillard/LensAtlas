# Copying lens with three lenses, one with changing index

- lens: US6141084A/example-3
- source: US6141084A
- example: Example 3 (Table 3), in text.md
- type: copying lens
- elements: 3
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 1
- object: infinity
- f_number: 8.0
- half_field_deg: 21.1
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
- Stop: 4.435 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.375 | 5.63 | 1.8044 / 39.6 |  |
| 2 | -72.886 | 1.04 | air |  |
| 3 | -52.543 | 1 | gradient |  |
| 4 | 47.158 | 8.87 | air |  |
| 5 | -44.561 | 7.63 | 1.7292 / 54.7 |  |
| 6 | -36.521 | 162.738 | air |  |

Materials are index / Abbe number.

n(z) = sum of N0j z^j, with z the distance from surface 3.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| gradient | 0.5876 | N00 | 1.6786043 |
| gradient | 0.5876 | N01 | -0.005574 |
| gradient | 0.5876 | N02 | 0.0006115625 |
| gradient | 0.5876 | N03 | 6e-07 |
| gradient | 0.5876 | N04 | 5.488125e-05 |
| gradient | 0.5876 | N05 | -1.6876e-05 |
| gradient | 0.5876 | N06 | 2.4289e-06 |
| gradient | 0.5876 | N07 | -5.04912e-06 |
| gradient | 0.5876 | N08 | -8.83893e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 170 | mm | 1.3 | printed | header of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the middle lens changes along the axis. The patent gives it as a sum of powers of z,
  counted from a point 5 in front of the lens. Here the same curve is written with z counted from
  surface 3. It falls from 1.6786 at the front to 1.6737 at the back.
- The patent gives the focal length without decimals. The table gives 169.6.
- In use a glass plate 3.90 thick lies in front of the lens and one 1.90 thick behind it (both
  1.5225 / 59.5). Their places are not printed, so they are left out.
- The lens copies at about natural size. The distances are not printed. The last thickness is the
  focus for a far object.
- The Abbe number of the middle lens changes too. Its formula is only in a drawing.
- The table prints -0.151928 x 10^-2 for the coefficient n_4. It must be -0.151928 x 10^-1: with it
  the index falls by 0.005 as printed and the focal length is 169.6. With the printed number the
  index would rise from 10 to 19.
- Stop: the text says that it is between the second and the third lens, without a distance. The
  middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
