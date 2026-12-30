# Document scanner lens of the double Gauss type, 50 mm, F/5.6

- lens: US4863251A/embodiment-1
- source: US4863251A
- example: Lens surface data table, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 50
- f_number: 5.6
- half_field_deg: 17
- magnification: -0.1102
- wavelength_um: 0.5876
- reading: AI

## Description

The lens of a document scanner, by Xerox. It images a line of the page onto a CCD sensor, nine times
smaller. Six lenses stand around the stop, four of them in cemented pairs. The picture is very sharp
and has less than 0.05 % distortion. From the patent "Double gauss lens for a raster input scanner".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 484.538 from surface 1.
- Stop: surface 6.
- F-number 5.6 (focal length divided by entrance pupil diameter).
- Half field: 17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.863 | 2.67 | 1.713 / 53.94 | LAC8 (Hoya) |
| 2 | 75.6383 | 0.7584 | air |  |
| 3 | 11.756 | 2.68 | 1.691 / 54.70 | LAC9 (Hoya) |
| 4 | 20.8345 | 1.71 | 1.69895 / 30.05 | FD15 (Hoya) |
| 5 | 9.5827 | 5.1627 | air |  |
| 6 | infinity | 8.8292 | air | stop |
| 7 | -11.0582 | 1.31 | 1.56138 / 45.23 | FEL4 (Hoya) |
| 8 | 99.1725 | 3.9641 | 1.58913 / 61.25 | BACD5 (Hoya) |
| 9 | -16.0504 | 0.2547 | air |  |
| 10 | -229.5088 | 2.4985 | 1.69350 / 50.76 | LACL5 (Hoya) |
| 11 | -31.7189 | 34.894 | air |  |

Materials are index / Abbe number. The remarks have the names of the glasses.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | text, nominal |
| total | length from object to image |  | 550 | mm | 6 | printed | text, approximately |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. It is calculated from the printed magnification of 0.1102.
- The patent prints 33.5779 mm behind the last lens. For the printed magnification the picture lies
  at 34.89 mm, and the length from object to image is then 549 mm, as the text says (about 550). The
  calculated distance is used. The cause of the difference is not known.
- The table was read by an AI from the text of the patent and traced before it was taken.
