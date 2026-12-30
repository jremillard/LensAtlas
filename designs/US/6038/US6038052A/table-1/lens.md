# Document scanner lens with a flat mirror behind two lenses, 22.4 mm, magnification -0.9

- lens: US6038052A/table-1
- source: US6038052A
- example: Table 1 in text.md
- type: document scanner lens
- elements: 2
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.4
- f_number: 4.26
- magnification: -0.9
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Eastman Kodak for a flat document scanner. The light passes two lenses, turns back at a
mirror and passes the same two lenses again, so a very short lens images the page onto a line sensor
beside it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 43.960521 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 9.600234 | 1.561812 | 1.80318 / 46.4 | element 1 |
| 2 | sphere | -28.780036 | 0.670771 | air |  |
| 3 | sphere | -13.466258 | 0.520604 | 1.64769 / 33.9 | element 2 |
| 4 | sphere | 13.145601 | 0.702812 | air |  |
| 5 | sphere | infinity | -0.702812 | mirror | stop |
| 6 | sphere | 13.145601 | -0.520604 | 1.64769 / 33.9 | element 2, on the way back |
| 7 | sphere | -13.466258 | -0.670771 | air |  |
| 8 | sphere | -28.780036 | -1.561812 | 1.80318 / 46.4 | element 1, on the way back |
| 9 | sphere | 9.600234 | -37.492858 | air |  |
| 10 | sphere | infinity | -0.7 | 1.525 / 59.8 | cover glass of the sensor |
| 11 | sphere | infinity | -1.09 | air |  |
| 12 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag | magnification |  | -0.9 |  | 0.005 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of the glass LASFN30 is printed as 1.808 and its Abbe number as
  40.8. The catalog has 1.80318 and 46.4. With the catalog numbers the focal length is 22.40 mm as
  printed and the image lies 0.3 mm behind the printed plane; with 1.808 the focal length is 21.89
  mm and the image 1.5 mm in front of it. SF2 (printed 1.648) has 1.64769 in the catalog and in
  table 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
