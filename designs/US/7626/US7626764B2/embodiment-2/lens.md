# Projection lens, four elements

- lens: US7626764B2/embodiment-2
- source: US7626764B2
- example: Table 2 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 82.52
- f_number: 3.41
- half_field_deg: 17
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

- Object at a distance of 909 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.25499 | 12.5 | 1.62041 / 60.3236 | element 1 |
| 2 | 32.98193 | 17.5604 | air |  |
| 3 | infinity | 8.639082 | air | stop |
| 4 | -13.55623 | 8.940455 | 1.755201 / 27.5795 | element 2 |
| 5 | -20.87062 | 1 | air |  |
| 6 | infinity | 12.5 | 1.62041 / 60.3236 | element 3 |
| 7 | -43.81359 | 51.76006 | air |  |
| 8 | 93.72847 | 12.6 | 1.743972 / 44.8504 | element 4 |
| 9 | infinity | 4.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 82.52 | mm | 0.25 | printed | Table 2 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 4.5 | mm | 0.1 | printed | Table 2 in text.md |
| f4 | focal length of element 4 |  | 125.98 | mm | 0.05 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the thickness behind surface 2 is printed 71.5604 and taken as 17.5604. As
  printed the focal length would be 271 mm; with 17.5604 it is 82.52 mm as printed, and the length
  of 130 mm follows.
- The table prints a last thickness of 3 mm; the printed total length puts the display 4.5 mm behind
  the last surface. The patent does not print the distance of the screen. 909 mm is calculated from
  the place of the display, about 0.9 m in all three embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
