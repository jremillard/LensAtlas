# Lamp optics of a mask aligner for chips, 6 lenses, for 405 nm

- lens: US4241389A/table-1
- source: US4241389A
- example: TABLE 1
- type: lithography, lighting
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.4047
- reading: AI

## Description

The lenses that light a mask in a machine for printing chips. A ring of flat mirrors around the lamp
makes many pictures of it, and the lenses mix their light evenly over the mask. The table runs from
the mask to the lamp. The space around lens 23 can change, and with it the angle of the light at the
mask. By Kasper Instruments.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at a violet wavelength. The patent does not name it. The indices are those of
  BK7 and fused silica at 404.7 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 7. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness. It is the last entry of the table; the
  patent does not say what lies there.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.779928 | 13.059867 | 1.530240 | BK7 |
| 2 | -616.600646 | 170.523332 | air |  |
| 3 | 47.85995 | 7.62 | 1.530219 | UBK7 |
| 4 | 110.8202 | 83.941971 | air |  |
| 5 | -113.499773 | 10.16 | 1.530219 | UBK7 |
| 6 | -26.29916 | 58.273137 | air |  |
| 7 | 293.618869 | 10.16 | 1.469610 | fused silica 7940 |
| 8 | -68.129912 | 129.54 | air |  |
| 9 | 150.049916 | 10.16 | 1.469610 | fused silica 7940 |
| 10 | -354.81006 | 0.0254 | air |  |
| 11 | 81.28 | 10.16 | 1.469610 | fused silica 7940 |
| 12 | 229.090322 | 936.142146 | air |  |

Materials are the index. The patent also prints a "dispersion factor", which is not an Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| afocal | angle of a ray that enters parallel to the axis at the height 1 mm, after surface 8 |  | 0 | rad | 2e-05 | printed | text (7) to (9): the space after lens 21 and the light at the mask are both parallel |

## Printed but not compared

- Dispersion factors DF: see [text.md](../text.md).

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- The first four lenses turn parallel light into parallel light almost exactly: their focal length
  together is 326 m. This proves that these rows are read correctly. For the last two lenses the
  patent has no number to compare with.
- The table was read by an AI from the text of the patent and traced before it was taken.
