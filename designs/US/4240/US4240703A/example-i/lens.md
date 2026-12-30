# Telephoto lens with inner focusing, I, f/4

- lens: US4240703A/example-i
- source: US4240703A
- example: EXAMPLE I in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.84722 to 1
- f_number: 4
- half_field_deg: 6.15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Telephoto lens". It has 7 elements with
spherical surfaces only. The focal length is 0.84722 to 1 mm at f/4, with a half field of 6.15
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

| position | focal length | object distance | d8 | d11 | d13 |
|---|---|---|---|---|---|
| 1 | 1 | inf | 0.132 | 0.1551 | 0.3057798 |
| 2 | 0.84722 | 9.13 | 0.2254 | 0.0617 | 0.2948597 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3488 | 0.0482 | 1.48749 / 70.1 | element 1 |
| 2 | -0.4895 | 0.0199 | air |  |
| 3 | -0.4278 | 0.0126 | 1.72342 / 38 | element 2 |
| 4 | 1.7887 | 0.0029 | air |  |
| 5 | 0.2946 | 0.033 | 1.48749 / 70.1 | element 3 |
| 6 | 33.865 | 0.0617 | air |  |
| 7 | 0.1607 | 0.0185 | 1.58913 / 61.1 | element 4 |
| 8 | 0.1294 | d8 | air |  |
| 9 | 0.3936 | 0.0101 | 1.7552 / 27.5 | element 5 |
| 10 | -130.8662 | 0.0076 | 1.66755 / 41.9 | element 6 |
| 11 | 0.1989 | d11 | air |  |
| 12 | 0.2116 | 0.0126 | 1.7552 / 27.5 | element 7 |
| 13 | 0.2193 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | EXAMPLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a focal length of 1.
- The table also prints 0.8439 as the focal length at the near setting. Calculated is 0.8472.
- The text places the diaphragm between surfaces 8 and 9, close to surface 8, without a distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
