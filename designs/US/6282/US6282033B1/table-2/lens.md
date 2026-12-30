# Digital camera lens with the stop in front, 5 elements, 10 mm

- lens: US6282033B1/table-2
- source: US6282033B1
- example: Table II, FIG. 2
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A lens for digital still cameras. The stop lies in front of all lenses, so a thin camera has room
for a shutter there. The first group is a cemented pair. From the patent "Lens with external
aperture stop".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/5.6 for drawings.
- Half field: 27 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.069231426 | air | stop |
| 2 | 44.530099 | 0.74988524 | 1.60342 / 38.01 |  |
| 3 | 3.6015366 | 1.8820225 | 1.85544 / 36.59 |  |
| 4 | -10.775653 | 0.8438336 | air |  |
| 5 | -4.0121198 | 0.7499969 | 1.76182 / 26.55 |  |
| 6 | 14.319591 | 0.72626772 | air |  |
| 7 | -7.5483354 | 1.0981703 | 1.6595 / 57.35 |  |
| 8 | -4.3839072 | 0.049998691 | air |  |
| 9 | 52.604912 | 1.5 | 1.6405 / 60.1 |  |
| 10 | -8.4658891 | 8.0506766 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.1 | printed | text after Table II, "about 10 mm" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field and focal length are from the text: "a field of view of +/-27 degrees", "about 10 mm". The
  F-number is missing in the text ("at a relative aperture.").
- **Misprint corrected:** the table prints the thickness 1.8820225 in the row of R2 and 0.0 in the
  row of R3. Both have the radius 3.6015366, so the two lenses are cemented, and the thickness
  belongs to the second one. With the two numbers changed over the focal length is 9.95 (6.16 as
  printed).
- **Misprint corrected:** the last distance is printed as 3.0506766. The image lies 8.28 behind the
  last surface on the axis and 8.24 with the field, so the first digit is wrong: 8.0506766 is used
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
