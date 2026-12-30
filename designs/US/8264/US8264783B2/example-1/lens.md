# Wide-angle lens, 6 elements, 1.56 mm, 163 degrees, f/2.5

- lens: US8264783B2/example-1
- source: US8264783B2
- example: Tables 1 and 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.56
- f_number: 2.5
- half_field_deg: 81.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens for small cameras by Hon Hai from the patent "Wide-angle lens system having short
overall length". It has 6 elements, all with spherical faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.907 | 0.7 | 1.816 / 46.626 | element 1 |
| 2 | 2.697 | 1.733 | air |  |
| 3 | 4.546 | 0.7 | 1.618 / 63.33 | element 2 |
| 4 | 1.98 | 1.697 | air |  |
| 5 | 2.399 | 0.66 | 1.755 / 27.512 | element 3 |
| 6 | 1.94 | 0.424 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 5.674 | 3.279 | 1.755 / 52.32 | element 4 |
| 9 | -3.2 | 0.03 | air |  |
| 10 | 6.407 | 2.4 | 1.729 / 54.68 | element 5 |
| 11 | -2.414 | 0.6 | 1.922 / 18.89 | element 6 |
| 12 | -12.359 | 1.615 | air |  |
| 13 | infinity | 0.85 | 1.5168 / 64.167336 | cover glass |
| 14 | infinity | 0.154 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.56 | mm | 0.00624 | printed | lens table of Tables 1 and 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.154 | mm | 0.035 | printed | table 1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
