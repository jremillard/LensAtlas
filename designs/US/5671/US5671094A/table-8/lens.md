# Zoom copying lens, 4 elements, 100 mm, f/6.3

- lens: US5671094A/table-8
- source: US5671094A
- example: Table 8 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 97.512 to 100
- f_number: 6.3
- half_field_deg: 18.5 to 18.5
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system in finite conjugate
distance". It has 4 elements with spherical surfaces only. The focal length is 97.512 to 100 mm at
f/6.3, with a half field of 18.5 to 18.5 degrees. The table gives 3 positions.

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
| 1 | 97.529 | -1.414 | 158.054 | 6.3 | 18.5 | 1.473 | 3.657 | 1.556 | 227.5032 |
| 2 | 100 | -1 | 193.38 | 6.3 | 21.4 | 1.267 | 2.872 | 1.267 | 193.3796 |
| 3 | 97.512 | -0.707 | 227.585 | 6.3 | 18.5 | 1.551 | 3.518 | 1.473 | 158.1176 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.153 | 4.323 | 1.65844 / 50.8 | element 1 |
| 2 | -70.856 | d2 | air |  |
| 3 | -43.092 | 1.436 | 1.58144 / 40.8 | element 2 |
| 4 | 35.844 | d4 | air |  |
| 5 | -35.844 | 1.436 | 1.58144 / 40.8 | element 3 |
| 6 | 43.092 | d6 | air |  |
| 7 | 70.856 | 4.323 | 1.65844 / 50.8 | element 4 |
| 8 | -28.153 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A zoom lens for copying at three sizes. The two outer elements and the two inner ones move against
  each other, so that the picture stays sharp when the lens is moved between original and drum.
- The object distance is not printed. It is calculated here from the printed magnification; the
  distance from the original to the picture then comes out as 403.8, 403.7, 403.8 mm in the three
  positions.
- The patent also prints the focal lengths of the first and second element over the whole focal
  length; the table gives 0.311 and 0.334, as printed.
- The lens is symmetrical at 1:1, so the diaphragm stands in the middle, in the space d4.
- The table was read by an AI from the text of the patent and traced before it was taken.
