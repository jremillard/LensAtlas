# Camera lens, 8 elements, 100 mm, f/6.3

- lens: US4126378A/embodiment-4
- source: US4126378A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 2.1083
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system having an
improved focusing capability". It has 8 elements with spherical surfaces only. The focal length is
100 mm at f/6.3, with a half field of 2.1083 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.1083 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.799 | 0.855 | 1.5168 / 64 | element 1 |
| 2 | 25.206 | 0.427 | air |  |
| 3 | 22.613 | 2.632 | 1.4339 / 95 | element 2 |
| 4 | -36.991 | 1.381 | air |  |
| 5 | -34.414 | 0.684 | 1.757 / 47.7 | element 3 |
| 6 | 125.078 | 1.776 | air |  |
| 7 | 26.177 | 1.538 | 1.4875 / 70.1 | element 4 |
| 8 | -407.01 | 28.886 | air |  |
| 9 | -9.205 | 0.256 | 1.6779 / 55.4 | element 5 |
| 10 | 9.134 | 0.684 | 1.5827 / 46.4 | element 6 |
| 11 | -20.903 | 1.197 | air |  |
| 12 | 55.207 | 0.564 | 1.5258 / 52.1 | element 7 |
| 13 | -10.041 | 1.709 | air |  |
| 14 | -16.682 | 0.256 | 1.67 / 57.1 | element 8 |
| 15 | 179.046 | 27.005 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 27.005 | mm | 0.12 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is worked out from the printed telephoto ratio (length from the first surface
  to the image divided by the focal length, 0.6985).
- For a total distance of 2000 between object and image d8 is 27.601 (printed "27,601"), d11 is
  0.362 and d13 is 3.829.
- The table was read by an AI from the text of the patent and traced before it was taken.
