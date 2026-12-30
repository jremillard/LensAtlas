# Endoscope objective, 5 elements, 0.323 mm

- lens: US6206825B1/embodiment-5
- source: US6206825B1
- example: Embodiment 5 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.323
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Illumination system for
endoscopes and an endoscope having the illumination system". It has 5 elements with spherical
surfaces only. The focal length is 0.323 mm, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1.7058 from surface 1.
- Stop: surface 6.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 60 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0886 | 1.883 / 40.78 | element 1 |
| 2 | 0.3152 | 0.1196 | air |  |
| 3 | infinity | 0.4896 | air |  |
| 4 | -2.9903 | 0.1772 | 1.84666 / 23.78 | element 2 |
| 5 | -0.6927 | 0.0066 | air |  |
| 6 | infinity | 0.0886 | 1.883 / 40.78 | stop |
| 7 | infinity | 0.0576 | air |  |
| 8 | infinity | 0.0886 | 1.51633 / 64.15 |  |
| 9 | infinity | 0.0443 | air |  |
| 10 | -2.185 | 0.0665 | 1.78472 / 25.71 | element 3 |
| 11 | 0.5047 | 0.3434 | 1.6968 / 55.53 | element 4 |
| 12 | -0.8824 | 0.2437 | air |  |
| 13 | 1.163 | 0.926 | 1.72916 / 54.68 | element 5 |
| 14 | infinity | 0.1772 | 1.54814 / 45.78 |  |
| 15 | infinity | 0.3545 | 1.514 / 75 |  |
| 16 | infinity | 0.1661 | 1.497 / 81.61 |  |
| 17 | infinity | 0.041 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.323 | mm | 0.001 | printed | Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 60 deg | 0.288 | mm | 0.01 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance and the image distance (0.041) are printed. The paraxial image of the object
  is at 0.0433.
- The lens is an adapter lens in front of a master lens that is the same in embodiments 1 to 6.
- Surface 3 is a field stop.
- The text of the patent labels the index of the second lens n1; the order shows that it is n2.
- The table was read by an AI from the text of the patent and traced before it was taken.
