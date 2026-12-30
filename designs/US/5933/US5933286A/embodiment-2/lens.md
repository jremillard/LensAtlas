# Wide angle lens, 5 elements, 1.67 mm, f/1.8

- lens: US5933286A/embodiment-2
- source: US5933286A
- example: TABLE 2 in text.md
- type: wide angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.67
- f_number: 1.8
- half_field_deg: 78.7
- wavelength_um: 0.5461
- reading: AI

## Description

A wide angle lens by Fuji Photo Optical Co., Ltd. from the patent "Image forming lens". It has 5
elements with spherical surfaces only. The focal length is 1.67 mm at f/1.8, with a half field of
78.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 78.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.518 | 0.8 | 1.90424 / 33.8 | element 1 |
| 2 | 4.713 | 2.1 | air |  |
| 3 | 21.181 | 0.8 | 1.50558 / 66.5 | element 2 |
| 4 | 3.636 | 7.1 | air |  |
| 5 | 9.091 | 3.4 | 1.51825 / 63.8 | element 3 |
| 6 | -12.618 | 2.2 | air |  |
| 7 | 7.929 | 2.3 | 1.80645 / 46.5 | element 4 |
| 8 | -5.329 | 0.1 | air |  |
| 9 | -4.358 | 0.8 | 1.85504 / 21.2 | element 5 |
| 10 | -8.314 | 0 | air |  |
| 11 | infinity | 4.5 | 1.51825 / 63.8 |  |
| 12 | infinity | 1.890852 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.67 | mm | 0.01 | printed | TABLE 2 in text.md |
| bf_air | paraxial image distance from surface 10, with the glass block counted as thickness / index |  | 4.85 | mm | 0.03 | printed | TABLE 2 in text.md, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it behind the front surface of the fourth lens (surface 7) but does not print
  the place. The rear surface of this lens is used.
- The indices are at the e line (546.1 nm), as the text says. The Abbe numbers are the printed ones.
- The last block (surfaces 11 and 12) stands for the filters and the cover glass of the sensor. It
  touches the last lens in the table (distance 0).
- The printed back focus is measured from the last lens with the block taken as air path.
- The radius of surface 7 is printed as 7.429. Used here: 7.929. Only with this one digit changed do
  the focal length and the back focus both follow (1.6705 and 4.848 mm; as printed 1.613 and 4.608).
- The table was read by an AI from the text of the patent and traced before it was taken.
