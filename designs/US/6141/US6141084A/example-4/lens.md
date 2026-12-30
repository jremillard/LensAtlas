# Copying lens with three lenses, one with changing index

- lens: US6141084A/example-4
- source: US6141084A
- example: Example 4 (Table 4), in text.md
- type: copying lens
- elements: 3
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 1
- object: infinity
- f_number: 10.0
- half_field_deg: 21.4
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
- Stop: 1.65 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.808 | 4.21 | 1.8064 / 38.6 |  |
| 2 | -88.101 | 1.51 | air |  |
| 3 | -56.975 | 4.65 | gradient |  |
| 4 | 66.299 | 3.3 | air |  |
| 5 | -39.342 | 7.73 | 1.7762 / 55.0 |  |
| 6 | -33.042 | 165.857 | air |  |

Materials are index / Abbe number.

n(z) = sum of N0j z^j, with z the distance from surface 3.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| gradient | 0.5876 | N00 | 1.7360863 |
| gradient | 0.5876 | N01 | -0.020076819 |
| gradient | 0.5876 | N02 | -0.003258958 |
| gradient | 0.5876 | N03 | 0.00010301223 |
| gradient | 0.5876 | N04 | 0.00035224846 |
| gradient | 0.5876 | N05 | 6.9715713e-05 |
| gradient | 0.5876 | N06 | -3.0365545e-05 |
| gradient | 0.5876 | N07 | -5.260919e-06 |
| gradient | 0.5876 | N08 | 1.9372418e-06 |
| gradient | 0.5876 | N09 | 6.7208763e-08 |
| gradient | 0.5876 | N0,10 | -5.6205202e-08 |
| gradient | 0.5876 | N0,11 | 4.11314e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 170 | mm | 1.3 | printed | header of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the middle lens changes along the axis. The patent gives it as a sum of powers of z,
  counted from a point 3.7 in front of the lens. Here the same curve is written with z counted from
  surface 3. It falls from 1.7361 at the front to 1.6611 at the back.
- The patent gives the focal length without decimals. The table gives 169.0.
- In use a glass plate 3.90 thick lies in front of the lens and one 1.90 thick behind it (both
  1.5225 / 59.5). Their places are not printed, so they are left out.
- The lens copies at about natural size. The distances are not printed. The last thickness is the
  focus for a far object.
- The Abbe number of the middle lens changes too. Its formula is only in a drawing.
- Stop: the text says that it is between the second and the third lens, without a distance. The
  middle of the space is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
