# Zoom copying lens, 4 elements, 100 mm, f/8

- lens: US5671094A/table-3
- source: US5671094A
- example: Table 3 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 97.246 to 100
- f_number: 8
- half_field_deg: 16.8 to 16.8
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system in finite conjugate
distance". It has 4 elements with spherical surfaces only. The focal length is 97.246 to 100 mm at
f/8, with a half field of 16.8 to 16.8 degrees. The table gives 3 positions.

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
| 1 | 97.272 | -1.414 | 158.146 | 8 | 16.8 | 1.331 | 3.423 | 1.331 | 226.8951 |
| 2 | 100 | -1 | 193.203 | 8 | 19.5 | 1.107 | 2.404 | 1.107 | 193.2031 |
| 3 | 97.246 | -0.707 | 227.011 | 8 | 16.8 | 1.328 | 3.227 | 1.328 | 158.2171 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.574 | 3.945 | 1.62299 / 58.1 | element 1 |
| 2 | -57.47 | d2 | air |  |
| 3 | -38.161 | 1.813 | 1.54072 / 47.2 | element 2 |
| 4 | 31.521 | d4 | air |  |
| 5 | -31.521 | 1.813 | 1.54072 / 47.2 | element 3 |
| 6 | 38.161 | d6 | air |  |
| 7 | 57.47 | 3.945 | 1.62299 / 58.1 | element 4 |
| 8 | -26.574 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A zoom lens for copying at three sizes. The two outer elements and the two inner ones move against
  each other, so that the picture stays sharp when the lens is moved between original and drum.
- The object distance is not printed. It is calculated here from the printed magnification; the
  distance from the original to the picture then comes out as 402.6, 402.5, 402.6 mm in the three
  positions.
- The patent also prints the focal lengths of the first and second element over the whole focal
  length; the table gives 0.297 and 0.316, as printed.
- The lens is symmetrical at 1:1, so the diaphragm stands in the middle, in the space d4.
- The table was read by an AI from the text of the patent and traced before it was taken.
