# Camera lens, 8 elements, not given mm, f/1.64

- lens: US11815741B2/table-1
- source: US11815741B2
- example: Table 1, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 1.64
- half_field_deg: 32.045
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Image capturing lens system".
It has 8 elements with spherical surfaces only. The patent prints no focal length; the table gives
6.202 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.045 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12 | 0.9093 | 1.772 / 49 | element 1 |
| 2 | 5.1925 | 2.9845 | air |  |
| 3 | -7.8568 | 1.5 | 1.534 / 56 | element 2 |
| 4 | -7.4973 | 0.66 | air |  |
| 5 | -5.0526 | 2.4164 | 1.64 / 23 | element 3 |
| 6 | -8.9647 | 0.2 | air |  |
| 7 | 14.3363 | 2.9 | 1.772 / 49 | element 4 |
| 8 | -15 | 1.7 | air |  |
| 9 | infinity | 3.876 | air | stop |
| 10 | 8.7221 | 2.8 | 1.534 / 56 | element 5 |
| 11 | -8.5043 | 0.2 | air |  |
| 12 | -5.5859 | 0.65 | 1.64 / 23 | element 6 |
| 13 | 16.6008 | 0.2 | air |  |
| 14 | 5.7327 | 1.7056 | 1.534 / 56 | element 7 |
| 15 | 17.4935 | 1.031 | air |  |
| 16 | 4.7268 | 1.5433 | 1.534 / 56 | element 8 |
| 17 | 4.7723 | 1.0201 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64 |  |
| 19 | infinity | 1.3 | air |  |
| 20 | infinity | 0.4 | 1.517 / 64 |  |
| 21 | infinity | 0.1007 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.1007 | mm | 0.12 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this
  example. The lens was taken because real rays focus sharply at the image plane that the printed
  distances give.
- Focal length: 6.202 mm follows from the table.
- The text of the patent has no table of aspheric terms, and with spherical surfaces real rays leave
  a blur of 0.02 to 0.3 mm. The surfaces are probably aspheric, and their terms are missing here.
