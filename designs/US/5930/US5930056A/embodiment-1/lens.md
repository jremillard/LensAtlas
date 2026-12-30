# Camera lens, 6 elements, 68.1 mm, f/4

- lens: US5930056A/embodiment-1
- source: US5930056A
- example: Preferred Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 68.1
- f_number: 4
- half_field_deg: 17.6
- magnification: -0.16535
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ricoh Company, Ltd from the patent "Gauss lens". It has 6 elements with spherical
surfaces only. The focal length is 68.1 mm at f/4, with a half field of 17.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 447.679 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.6 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.023 | 5.19 | 1.72 / 50.25 | element 1 |
| 2 | 73.912 | 0.86 | air |  |
| 3 | 21.956 | 5.06 | 1.51633 / 64.15 | element 2 |
| 4 | 107.876 | 2 | 1.62004 / 36.26 | element 3 |
| 5 | 14.866 | 6.99 | air |  |
| 6 | infinity | 11.05 | air | stop |
| 7 | -13.637 | 2 | 1.69895 / 30.12 | element 4 |
| 8 | -26.019 | 3.96 | 1.713 / 53.84 | element 5 |
| 9 | -19.389 | 0.2 | air |  |
| 10 | -137.969 | 5.14 | 1.713 / 53.84 | element 6 |
| 11 | -30.883 | 53.55815 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 68.1 | mm | 0.272 | printed | Preferred Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed ratios of the group focal lengths to the whole (0.826, 0.799, 1.553 and 1.064) are for
  the e line; at the d line the table gives 0.830, 0.803, 1.555 and 1.068. All ratios of radii and
  spaces follow exactly.
- The patent also lists a cover glass of the sensor, 1.0 thick with 1.51633 / 64.15, without its
  distance. It is left out.
- Object distance: calculated from the printed magnification, -0.16535, like the distance of the
  image. The object height is printed as 152.4.
- The table was read by an AI from the text of the patent and traced before it was taken.
