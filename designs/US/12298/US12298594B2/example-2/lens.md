# Microscope objective, 13 elements, 3 mm

- lens: US12298594B2/example-2
- source: US12298594B2
- example: Example 2
- type: microscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- wavelength_um: 0.1934
- reading: program

## Description

A microscope objective by KYOCERA SOC Corporation from the patent "Objective lens". It has 13
elements with spherical surfaces only. The focal length is 3 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength 193.4 nm. The patent gives no Abbe numbers.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 5.4.
- Field: image heights up to 0.09.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 21.88863 | air |  |
| 2 | infinity | -21.88863 | air |  |
| 3 | -37.79722 | 2.7 | 1.50135 | element 1 |
| 4 | 19.36264 | 29.23541 | air |  |
| 5 | 269.98836 | 4.05 | 1.50135 | element 2 |
| 6 | -20.24852 | 0.405 | air |  |
| 7 | 38.18273 | 2.7 | 1.56026 | element 3 |
| 8 | 12.48357 | 54.81131 | air |  |
| 9 | -19.36264 | 4.05 | 1.56026 | element 4 |
| 10 | 108.03897 | 3.4062 | air |  |
| 11 | -129.72959 | 8.1 | 1.50135 | element 5 |
| 12 | -36.45875 | 0.405 | air |  |
| 13 | 269.98836 | 9.45 | 1.50135 | element 6 |
| 14 | -51.99409 | 0.405 | air |  |
| 15 | 269.98836 | 4.725 | 1.56026 | element 7 |
| 16 | 60.88181 | 1.07561 | air |  |
| 17 | 56.96619 | 14.58 | 1.50135 | element 8 |
| 18 | -93.31116 | 0.405 | air |  |
| 19 | 78.18587 | 4.05 | 1.56026 | element 9 |
| 20 | 36.91061 | 3.37633 | air |  |
| 21 | 46.17257 | 12.15 | 1.50135 | element 10 |
| 22 | -269.98836 | 2.69887 | air |  |
| 23 | 35.13934 | 9.45 | 1.50135 | element 11 |
| 24 | 91.81046 | 0.405 | air |  |
| 25 | 23.9463 | 9.18 | 1.56026 | element 12 |
| 26 | 38.4389 | 0.405 | air |  |
| 27 | 15.46305 | 9.045 | 1.56026 | element 13 |
| 28 | 27.5553 | 7.70294 | air | to the specimen |

Materials are given by their index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 7.70294 | mm | 0.0308 | printed | printed distance to the object plane |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it is 2 × focal length × numerical aperture, with the printed numerical aperture of 0.9.
- Field: the patent prints a field of view with the diameter 0.18.
