# Wide angle lens, 5 elements, 1.66 mm, f/1.8

- lens: US5933286A/embodiment-4
- source: US5933286A
- example: TABLE 4 in text.md
- type: wide angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.66
- f_number: 1.8
- half_field_deg: 79
- wavelength_um: 0.5461
- reading: AI

## Description

A wide angle lens by Fuji Photo Optical Co., Ltd. from the patent "Image forming lens". It has 5
elements with spherical surfaces only. The focal length is 1.66 mm at f/1.8, with a half field of 79
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.419 | 0.8 | 1.73692 / 51 | element 1 |
| 2 | 4.935 | 2.2 | air |  |
| 3 | 54.415 | 0.8 | 1.73234 / 54.4 | element 2 |
| 4 | 3.965 | 7.1 | air |  |
| 5 | 10.02 | 3.5 | 1.50558 / 66.5 | element 3 |
| 6 | -12.34 | 4.5 | air |  |
| 7 | 6.078 | 2.5 | 1.6738 / 57 | element 4 |
| 8 | -5.538 | 0.1 | air |  |
| 9 | -4.211 | 1 | 1.63004 / 35.4 | element 5 |
| 10 | -7.975 | 0 | air |  |
| 11 | infinity | 4.5 | 1.51825 / 63.8 |  |
| 12 | infinity | 1.908 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.66 | mm | 0.01 | printed | TABLE 4 in text.md |
| bf_air | paraxial image distance from surface 10, with the glass block counted as thickness / index |  | 4.85 | mm | 0.03 | printed | TABLE 4 in text.md, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it behind the front surface of the fourth lens (surface 7) but does not print
  the place. The rear surface of this lens is used.
- The indices are at the e line (546.1 nm), as the text says. The Abbe numbers are the printed ones.
- The last block (surfaces 11 and 12) stands for the filters and the cover glass of the sensor. It
  touches the last lens in the table (distance 0).
- The printed back focus is measured from the last lens with the block taken as air path.
- The table was read by an AI from the text of the patent and traced before it was taken.
