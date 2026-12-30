# Projection lens, four elements

- lens: US7626764B2/embodiment-3
- source: US7626764B2
- example: Table 3 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.53
- f_number: 3.44
- half_field_deg: 16.5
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

- Object at a distance of 884 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.14608 | 12.8 | 1.651597 / 58.5507 | element 1 |
| 2 | 34.77398 | 14.76302 | air |  |
| 3 | infinity | 9.944934 | air | stop |
| 4 | -13.71061 | 9.668122 | 1.784696 / 26.2912 | element 2 |
| 5 | -22.50503 | 1.3 | air |  |
| 6 | infinity | 9.698434 | 1.62041 / 60.3236 | element 3 |
| 7 | -43.81694 | 49.42549 | air |  |
| 8 | 92.80003 | 12.8 | 1.743972 / 44.8504 | element 4 |
| 9 | infinity | 4.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 84.53 | mm | 0.25 | printed | Table 3 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 4.6 | mm | 0.1 | printed | Table 3 in text.md |
| f4 | focal length of element 4 |  | 124.74 | mm | 0.05 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent exchanged two values of embodiments 1 and 3: the focal length of lens 4 (124.74 and
  130.81 mm) and the distance BFL3 (66.83 and 69.84 mm). The tables give them the other way round.
- The table prints a last thickness of 3 mm; the printed total length puts the display 4.6 mm behind
  the last surface. The patent does not print the distance of the screen. 884 mm is calculated from
  the place of the display, about 0.9 m in all three embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
