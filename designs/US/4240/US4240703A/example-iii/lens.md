# Telephoto lens with inner focusing, III, f/4

- lens: US4240703A/example-iii
- source: US4240703A
- example: EXAMPLE III in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.84904 to 1
- f_number: 4
- half_field_deg: 6.15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens". It has 8 elements with
spherical surfaces only. The focal length is 0.84904 to 1 mm at f/4, with a half field of 6.15
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d8 | d11 | d14 |
|---|---|---|---|---|---|
| 1 | 1 | inf | 0.0804 | 0.1662 | 0.3010629 |
| 2 | 0.84904 | 9.13 | 0.1596 | 0.087 | 0.2902475 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4293 | 0.0253 | 1.48749 / 70.1 | element 1 |
| 2 | 1.8527 | 0.0015 | air |  |
| 3 | 0.287 | 0.0507 | 1.48749 / 70.1 | element 2 |
| 4 | -1.0759 | 0.0166 | air |  |
| 5 | -0.9899 | 0.0152 | 1.7552 / 27.5 | element 3 |
| 6 | 1.3118 | 0.0917 | air |  |
| 7 | 0.1395 | 0.0096 | 1.58913 / 61.1 | element 4 |
| 8 | 0.1232 | d8 | air |  |
| 9 | 0.3984 | 0.0101 | 1.7552 / 27.5 | element 5 |
| 10 | 1.7566 | 0.0076 | 1.66755 / 41.9 | element 6 |
| 11 | 0.1965 | d11 | air |  |
| 12 | 0.2569 | 0.0152 | 1.69895 / 30.1 | element 7 |
| 13 | 2.0522 | 0.0076 | 1.72342 / 38 | element 8 |
| 14 | 0.2728 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | EXAMPLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1.
- The table also prints 0.8459 as the focal length at the near setting. Calculated is 0.8490.
- The first radius is printed as 6.4293. Used here: 0.4293. The printed Petzval value of this
  surface, 0.7633, gives exactly this radius, and with it the focal length fits.
- The space behind surface 11 at the near setting is printed as 0.870. Used here: 0.0870; the two
  spaces have the same sum at both settings.
- The text places the diaphragm between surfaces 8 and 9, close to surface 8, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
