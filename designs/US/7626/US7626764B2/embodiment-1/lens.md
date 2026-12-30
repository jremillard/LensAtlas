# Projection lens, four elements

- lens: US7626764B2/embodiment-1
- source: US7626764B2
- example: Table 1 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.91
- f_number: 3.41
- half_field_deg: 16.86
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a single display panel, four single lenses with spherical faces. By Hon Hai
Precision Industry Co., Ltd., from the patent "Projecting lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 902 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.05737 | 12 | 1.696797 / 55.5322 | element 1 |
| 2 | 35.18796 | 22.53765 | air |  |
| 3 | infinity | 7.933927 | air | stop |
| 4 | -14.61593 | 9.688149 | 1.84666 / 23.7779 | element 2 |
| 5 | -22.67261 | 1 | air |  |
| 6 | infinity | 12 | 1.696797 / 55.5322 | element 3 |
| 7 | -47.49873 | 53.24028 | air |  |
| 8 | 67.60116 | 12 | 1.5168 / 64.1673 | element 4 |
| 9 | infinity | 4.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 82.91 | mm | 0.25 | printed | Table 1 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 4.6 | mm | 0.1 | printed | Table 1 in text.md |
| f4 | focal length of element 4 |  | 130.81 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the Abbe number 53.5322 for the third lens, claim 1 prints 55.5322, the number of
  the same glass in the first lens. 55.5322 is taken.
- The patent exchanged two values of embodiments 1 and 3: the focal length of lens 4 (124.74 and
  130.81 mm) and the distance BFL3 (66.83 and 69.84 mm). The tables give them the other way round.
- The table prints a last thickness of 3 mm; the printed total length puts the display 4.6 mm behind
  the last surface. The patent does not print the distance of the screen. 902 mm is calculated from
  the place of the display, about 0.9 m in all three embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
