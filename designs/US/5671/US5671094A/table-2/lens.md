# Zoom copying lens, 4 elements, 100 mm, f/8

- lens: US5671094A/table-2
- source: US5671094A
- example: Table 2 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 97.263 to 100
- f_number: 8
- half_field_deg: 19 to 19
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system in finite conjugate
distance". It has 4 elements with spherical surfaces only. The focal length is 97.263 to 100 mm at
f/8, with a half field of 19 to 19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | F-number | half field (deg) | d2 | d4 | d6 | d8 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 97.283 | -1.414 | 157.119 | 8 | 19 | 1.335 | 4.239 | 1.395 | 226.2549 |
| 2 | 100 | -1 | 192.461 | 8 | 22 | 1.114 | 3.075 | 1.114 | 192.4619 |
| 3 | 97.263 | -0.707 | 226.353 | 8 | 19 | 1.39 | 4.075 | 1.334 | 157.1931 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.81 | 5.008 | 1.6228 / 56.9 | element 1 |
| 2 | -58.097 | d2 | air |  |
| 3 | -38.526 | 1.168 | 1.54869 / 45.4 | element 2 |
| 4 | 34.756 | d4 | air |  |
| 5 | -34.756 | 1.168 | 1.54869 / 45.4 | element 3 |
| 6 | 38.526 | d6 | air |  |
| 7 | 58.097 | 5.008 | 1.6228 / 56.9 | element 4 |
| 8 | -27.81 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A zoom lens for copying at three sizes. The two outer elements and the two inner ones move against
  each other, so that the picture stays sharp when the lens is moved between original and drum.
- The object distance is not printed. It is calculated here from the printed magnification; the
  distance from the original to the picture then comes out as 402.7, 402.6, 402.7 mm in the three
  positions.
- The patent also prints the focal lengths of the first and second element over the whole focal
  length; the table gives 0.309 and 0.331, as printed.
- The lens is symmetrical at 1:1, so the diaphragm stands in the middle, in the space d4.
- The table was read by an AI from the text of the patent and traced before it was taken.
