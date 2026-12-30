# Zoom copying lens, 4 elements, 100 mm, f/10

- lens: US5671094A/table-6
- source: US5671094A
- example: Table 6 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 89.304 to 100
- f_number: 10
- half_field_deg: 15.8 to 15.8
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system in finite conjugate
distance". It has 4 elements with spherical surfaces only. The focal length is 89.304 to 100 mm at
f/10, with a half field of 15.8 to 15.8 degrees. The table gives 3 positions.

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
| 1 | 89.316 | -2 | 126.177 | 10 | 15.8 | 2.21 | 4.621 | 2.21 | 260.1493 |
| 2 | 100 | -1 | 194.594 | 10 | 20.7 | 1.37 | 3.009 | 1.37 | 194.5935 |
| 3 | 89.304 | -0.5 | 260.357 | 10 | 15.8 | 2.201 | 4.281 | 2.201 | 126.4013 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.404 | 2.234 | 1.62299 / 58.1 | element 1 |
| 2 | -75.154 | d2 | air |  |
| 3 | -39.957 | 0.846 | 1.54072 / 47.2 | element 2 |
| 4 | 29.389 | d4 | air |  |
| 5 | -29.389 | 0.846 | 1.54072 / 47.2 | element 3 |
| 6 | 39.957 | d6 | air |  |
| 7 | 75.154 | 2.234 | 1.62299 / 58.1 | element 4 |
| 8 | -23.404 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A zoom lens for copying at three sizes. The two outer elements and the two inner ones move against
  each other, so that the picture stays sharp when the lens is moved between original and drum.
- The object distance is not printed. It is calculated here from the printed magnification; the
  distance from the original to the picture then comes out as 401.5, 401.1, 401.6 mm in the three
  positions.
- The patent also prints the focal lengths of the first and second element over the whole focal
  length; the table gives 0.289 and 0.312, as printed.
- The lens is symmetrical at 1:1, so the diaphragm stands in the middle, in the space d4.
- The table was read by an AI from the text of the patent and traced before it was taken.
