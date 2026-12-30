# f-theta scanning lens for lasers of red, green and blue light, three lenses

- lens: US5694251A/table-17
- source: US5694251A
- example: Table 17, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 27.85
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for laser printers and film recorders that work with three colors at the same time, by Fuji
Photo Film. The three laser beams must meet at every point of the line. A single lens and a cemented
pair do it. From the patent "F.theta. lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Half field: 27.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1422 | air | deflecting mirror |
| 2 | 1.21407 | 0.0948 | 1.49700 / 81.6 |  |
| 3 | -0.11808 | 0.01896 | 1.53996 / 59.7 |  |
| 4 | -0.49715 | 0.21251 | air |  |
| 5 | -0.16849 | 0.0237 | 1.56873 / 63.1 |  |
| 6 | -0.18138 | 0.75813 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | text: scaled to a focal length of 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text leaves the indices of glass 1.53996 (Abbe number 59.7) and 1.56873 (Abbe number 63.1)
  blank. The index was calculated from the focal length of 1 and the printed image distance, and the
  glass with this Abbe number was taken. Both then agree with the table.
- Thickness 2 is printed as 0.1896. The neighboring tables have 0.01896. With it the unprinted
  indices calculated from the focal length and the image distance are those of common glasses.
  0.01896 is used.
- All lengths are in units of the focal length, written here as mm. The printed focal length is 1 at
  the middle wavelength of 532 nm. It is nearly the same at the d line.
- The lens is made for lasers of 473, 532 and 680 nm. The indices and Abbe numbers are those of the
  d line.
- The patent prints a field curvature of 0.026 and an f-theta error of 1.40 %, without saying how
  they are measured. A ray trace over the half field gives focus shifts of the same size, so the
  table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
