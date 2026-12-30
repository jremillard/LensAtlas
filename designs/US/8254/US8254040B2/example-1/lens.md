# Fisheye lens, 5 elements, 174 degrees, f/2.5

- lens: US8254040B2/example-1
- source: US8254040B2
- example: Table 1, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 2.5
- half_field_deg: 87
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens for small cameras by Hon Hai from the patent "Super-wide-angle lens system and
imaging module having same". It has 5 elements, all with spherical faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 87 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.505 | 0.825 | 1.77 / 47.8 | element 1 |
| 2 | 2.466 | 1.678 | air |  |
| 3 | 7.052 | 0.5 | 1.52 / 65.1 | element 2 |
| 4 | 2.33 | 1.92 | air |  |
| 5 | 3.878 | 1.18 | 1.84 / 24.6 | element 3 |
| 6 | 37.211 | 1.137 | air |  |
| 7 | infinity | 0.15 | air | stop |
| 8 | 3.886 | 1.959 | 1.786 / 50.00 | element 4 |
| 9 | -2.775 | 0.228 | air |  |
| 10 | -1.993 | 0.325 | 1.92 / 18.9 | element 5 |
| 11 | -3.128 | 0.803 | air |  |
| 12 | infinity | 0.3 | 1.516 / 64.167 | cover glass |
| 13 | infinity | 1.22732 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface | calculated | 1.227 | mm | 0.01 | printed | not printed, calculated from table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length and no distance from the cover glass to the image. The table
  gives a focal length of 1.478 mm. With the calculated focus the lens is sharp over the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
