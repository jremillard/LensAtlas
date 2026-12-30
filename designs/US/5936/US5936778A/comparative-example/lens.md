# Endoscope objective, 4 elements, 1 mm

- lens: US5936778A/comparative-example
- source: US5936778A
- example: Comparative example (Table 11) in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 59.625
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens for
endoscope". It has 4 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 59.625 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.0818 from surface 1.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 59.625 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.4697 | 0.4041 | 1.883 / 41 | element 1 |
| 2 | 0.777 | 1.4816 | air |  |
| 3 | infinity | 0.0539 | air | stop |
| 4 | -10.7757 | 1.0512 | 1.71301 / 53.9 | element 2 |
| 5 | -1.7152 | 0.1347 | air |  |
| 6 | 11.8525 | 1.2123 | 1.71301 / 53.9 | element 3 |
| 7 | -1.2266 | 0.4714 | 1.84666 / 23.8 | element 4 |
| 8 | -2.9232 | 0.8113 | air |  |
| 9 | infinity | 4.3171 | 1.5592 / 53.9 |  |
| 10 | infinity | 0.0002026217 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Comparative example (Table 11) in text.md |
| ih | image height of the chief ray, magnitude | 59.625 deg | 0.87 | mm | 0.015 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The printed back focus of 3.465 is the paraxial focus behind surface 8 with the glass block
  replaced by air. It follows from the table.
- The text of the patent prints 1.88830 for the glass of Abbe number 41.0. It is 1.88300, as in the
  other tables: the printed focal lengths then follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
