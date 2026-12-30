# Camera lens, 10 elements, 152.4 mm, f/2.8

- lens: US4494829A/table-1
- source: US4494829A
- example: TABLE I in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 152.4
- f_number: 2.8
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by ? from the patent "Curved field photographic objective". It has 10 elements with
spherical surfaces only. The focal length is 152.4 mm at f/2.8, with a half field of 25.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 17.327 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.086 | 10.616 | 1.74931 / 35 | element 1 |
| 2 | 442.245 | 0.25 | air |  |
| 3 | 65.984 | 9.81 | 1.67252 / 32.2 | element 2 |
| 4 | 36.141 | 12.205 | 1.745 / 46.4 | element 3 |
| 5 | 104.861 | 1.815 | air |  |
| 6 | 221.868 | 2.8 | 1.69875 / 30.1 | element 4 |
| 7 | 46.207 | 20.927 | air |  |
| 8 | -78.372 | 2.77 | 1.74931 / 35 | element 5 |
| 9 | -93.697 | 0.25 | air |  |
| 10 | 94.767 | 7.75 | 1.745 / 46.4 | element 6 |
| 11 | -104.131 | 2.53 | 1.65429 / 33.7 | element 7 |
| 12 | 87.238 | 1.957 | air |  |
| 13 | 280.987 | 19.368 | 1.80785 / 40.7 | element 8 |
| 14 | -91.07 | 10.914 | 1.70166 / 41 | element 9 |
| 15 | -71.562 | 11.206 | 1.71686 / 48 | element 10 |
| 16 | -184.989 | 84.74 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 152.4 | mm | 0.61 | printed | TABLE I in text.md |
| bf | paraxial focus from the last surface |  | 84.74 | mm | 0.9144 | printed | TABLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved: the patent gives a theoretical radius of about 1237 mm for the film of a 6
  inch lens; the radius and the place used in the camera were found by tests. The largest departure
  from a plane is about 1.2 mm. The calculation here uses a plane.
- Two spaces are printed as edge contacts only: at a height of 26.5 between surfaces 5 and 6, and at
  22.0 between surfaces 12 and 13. The spaces on the axis follow from the radii: 1.815 and 1.957.
  With them the printed focal length and back focus come out.
- The table calls surface 3 R2 a second time.
- The table was read by an AI from the text of the patent and traced before it was taken.
