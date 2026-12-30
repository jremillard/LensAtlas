# Printer lens from a cluster of lenses, 4 elements, 129 mm, f/10.5

- lens: US5745307A/lens-1
- source: US5745307A
- example: Table 1 in text.md
- type: copying lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 129
- f_number: 10.5
- half_field_deg: 12.9
- magnification: -0.5
- wavelength_um: 0.5461
- reading: AI

## Description

A copying lens by Eastman Kodak Company from the patent "Cluster lens system such as for use in
photographic printers". It has 4 elements with spherical surfaces only. The focal length is 129 mm
at f/10.5, with a half field of 12.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are printed with three decimals. Refractive index is at the e line (546.1 nm), the
  green of the patent, Abbe number at the d line.

## System

- Object at a distance of 374 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 46.11.
- Image plane: the last thickness is the calculated paraxial image. The printed distance is an
  expected result.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 346.194 | 4.163 | 1.691 / 54.7 | element 1 |
| 2 | -34.7582 | 1.5 | air |  |
| 3 | -35.1825 | 1 | 1.755 / 27.6 | element 2 |
| 4 | -91.8203 | 0.1 | air |  |
| 5 | infinity | 1.678 | air | stop |
| 6 | -17.7845 | 4.657 | 1.683 / 44.7 | element 3 |
| 7 | -20.001 | 0.599 | air |  |
| 8 | 20.001 | 4.657 | 1.683 / 44.7 | element 4 |
| 9 | 17.7845 | 184.1924 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 129 | mm | 0.6 | printed | Table 1 in text.md |
| image_distance | distance from the last surface to the image |  | 184 | mm | 2 | printed | text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives the object and image distances and the magnification as rounded numbers ("about").
- Several such lenses stand side by side in a photographic printer and make prints of different size
  at once.
- US5650878A describes the same lens; it is not entered again there.
- The table was read by an AI from the text of the patent and traced before it was taken.
