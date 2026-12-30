# Wide angle lens, 5 elements, 1.67 mm, f/1.8

- lens: US5933286A/embodiment-3
- source: US5933286A
- example: TABLE 3 in text.md
- type: wide angle lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.67
- f_number: 1.8
- half_field_deg: 82.3
- wavelength_um: 0.5461
- reading: AI

## Description

A wide angle lens by Fuji Photo Optical Co., Ltd. from the patent "Image forming lens". It has 5
elements with spherical surfaces only. The focal length is 1.67 mm at f/1.8, with a half field of
82.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: not given. Use surface 8. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 82.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.163 | 1.4 | 1.71615 / 53.7 | element 1 |
| 2 | 4.44 | 2.4 | air |  |
| 3 | -29.09 | 3.4 | 1.71615 / 53.7 | element 2 |
| 4 | 3.392 | 2.6 | air |  |
| 5 | 6.597 | 4.3 | 1.66151 / 50.6 | element 3 |
| 6 | -11.585 | 2.6 | air |  |
| 7 | 7.02 | 2.2 | 1.71615 / 53.7 | element 4 |
| 8 | -4.628 | 0.1 | air |  |
| 9 | -3.398 | 0.8 | 1.85504 / 23.6 | element 5 |
| 10 | -4.815 | 0 | air |  |
| 11 | infinity | 4.5 | 1.51825 / 63.8 |  |
| 12 | infinity | 2.022204 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.67 | mm | 0.01 | printed | TABLE 3 in text.md |
| bf_air | paraxial image distance from surface 10, with the glass block counted as thickness / index |  | 4.96 | mm | 0.03 | printed | TABLE 3 in text.md, Bf |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives a focal length of 1.660 mm and a back focus of 4.986 mm, 0.6 percent off the
  printed 1.67 and 4.96. No single wrong digit of a radius or thickness explains that.
- Stop: the text puts it behind the front surface of the fourth lens (surface 7) but does not print
  the place. The rear surface of this lens is used.
- The indices are at the e line (546.1 nm), as the text says. The Abbe numbers are the printed ones.
- The last block (surfaces 11 and 12) stands for the filters and the cover glass of the sensor. It
  touches the last lens in the table (distance 0).
- The printed back focus is measured from the last lens with the block taken as air path.
- The table was read by an AI from the text of the patent and traced before it was taken.
