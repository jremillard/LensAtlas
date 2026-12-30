# Zoom copying lens, 4 elements, 100 mm, f/5.6

- lens: US5671094A/table-1
- source: US5671094A
- example: Table 1 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 97.334 to 100
- f_number: 5.6
- half_field_deg: 16 to 15.1
- wavelength_um: 0.5876
- reading: AI

## Description

A copying lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system in finite conjugate
distance". It has 4 elements with spherical surfaces only. The focal length is 97.334 to 100 mm at
f/5.6, with a half field of 16 to 15.1 degrees. The table gives 3 positions.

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
| 1 | 99.155 | -1.224 | 169.362 | 5.6 | 16 | 2.955 | 2.793 | 3.064 | 210.2594 |
| 2 | 100 | -1 | 190.031 | 5.6 | 17.5 | 2.868 | 2.604 | 2.868 | 190.0308 |
| 3 | 97.334 | -0.707 | 224.302 | 5.6 | 15.1 | 3.366 | 2.966 | 3.205 | 154.6599 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.264 | 5.391 | 1.62041 / 60.3 | element 1 |
| 2 | -89.946 | d2 | air |  |
| 3 | -42.155 | 1.332 | 1.53256 / 46 | element 2 |
| 4 | 47.505 | d4 | air |  |
| 5 | -47.505 | 1.332 | 1.53256 / 46 | element 3 |
| 6 | 42.155 | d6 | air |  |
| 7 | 89.946 | 5.391 | 1.62041 / 60.3 | element 4 |
| 8 | -31.264 | d8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A zoom lens for copying at three sizes. The two outer elements and the two inner ones move against
  each other, so that the picture stays sharp when the lens is moved between original and drum.
- The object distance is not printed. It is calculated here from the printed magnification; the
  distance from the original to the picture then comes out as 401.9, 401.8, 401.9 mm in the three
  positions.
- The patent also prints the focal lengths of the first and second element over the whole focal
  length; the table gives 0.380 and 0.417, as printed.
- The lens is symmetrical at 1:1, so the diaphragm stands in the middle, in the space d4.
- The table was read by an AI from the text of the patent and traced before it was taken.
