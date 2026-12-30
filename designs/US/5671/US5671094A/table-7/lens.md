# Zoom copying lens, 4 elements, 100 mm, f/8

- lens: US5671094A/table-7
- source: US5671094A
- example: Table 7 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 97.265 to 100
- f_number: 8
- half_field_deg: 18.5 to 18.5
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system in finite conjugate
distance". It has 4 elements with spherical surfaces only. The focal length is 97.265 to 100 mm at
f/8, with a half field of 18.5 to 18.5 degrees. The table gives 3 positions.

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
| 1 | 97.281 | -1.414 | 157.467 | 8 | 18.5 | 1.354 | 3.667 | 1.411 | 226.583 |
| 2 | 100 | -1 | 192.749 | 8 | 21.4 | 1.136 | 2.599 | 1.136 | 192.7487 |
| 3 | 97.265 | -0.707 | 226.682 | 8 | 18.5 | 1.406 | 3.511 | 1.353 | 157.5415 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.912 | 5.044 | 1.60311 / 60.7 | element 1 |
| 2 | -55.789 | d2 | air |  |
| 3 | -36.805 | 1.083 | 1.53172 / 48.9 | element 2 |
| 4 | 33.792 | d4 | air |  |
| 5 | -33.792 | 1.083 | 1.53172 / 48.9 | element 3 |
| 6 | 36.805 | d6 | air |  |
| 7 | 55.789 | 5.044 | 1.60311 / 60.7 | element 4 |
| 8 | -26.912 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A zoom lens for copying at three sizes. The two outer elements and the two inner ones move against
  each other, so that the picture stays sharp when the lens is moved between original and drum.
- The object distance is not printed. It is calculated here from the printed magnification; the
  distance from the original to the picture then comes out as 402.7, 402.6, 402.7 mm in the three
  positions.
- The patent also prints the focal lengths of the first and second element over the whole focal
  length; the table gives 0.308 and 0.330, as printed.
- The lens is symmetrical at 1:1, so the diaphragm stands in the middle, in the space d4.
- The table was read by an AI from the text of the patent and traced before it was taken.
