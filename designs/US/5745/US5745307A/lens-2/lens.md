# Printer lens from a cluster of lenses, 5 elements, 87 mm, f/6

- lens: US5745307A/lens-2
- source: US5745307A
- example: Table 2 in text.md
- type: copying lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 87
- f_number: 6
- half_field_deg: 13.3
- magnification: -0.25
- wavelength_um: 0.5461
- reading: AI

## Description

A copying lens by Eastman Kodak Company from the patent "Cluster lens system such as for use in
photographic printers". It has 5 elements with spherical surfaces only. The focal length is 87 mm at
f/6, with a half field of 13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are printed with three decimals. Refractive index is at the e line (546.1 nm), the
  green of the patent, Abbe number at the d line.

## System

- Object at a distance of 364 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 27.28.
- Image plane: the last thickness is the calculated paraxial image. The printed distance is an
  expected result.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 157.335 | 5.108 | 1.636 / 35.3 | element 1 |
| 2 | -157.335 | 4 | 1.62 / 60.3 | element 2 |
| 3 | 21.8514 | 10.552 | air |  |
| 4 | 45.3478 | 5.725 | 1.575 / 41.5 | element 3 |
| 5 | -467.041 | 20.141 | air |  |
| 6 | infinity | 0.923 | air | stop |
| 7 | -353.897 | 2 | 1.755 / 27.6 | element 4 |
| 8 | 50.6343 | 2.456 | air |  |
| 9 | 71.3476 | 5 | 1.62 / 60.3 | element 5 |
| 10 | -32.7676 | 156.4447 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87 | mm | 0.6 | printed | Table 2 in text.md |
| image_distance | distance from the last surface to the image |  | 156 | mm | 2.5 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the object and image distances and the magnification as rounded numbers ("about").
- Several such lenses stand side by side in a photographic printer and make prints of different size
  at once.
- The table was read by an AI from the text of the patent and traced before it was taken.
