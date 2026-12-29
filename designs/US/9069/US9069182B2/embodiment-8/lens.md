# Microscope tube lens, 6 elements, 180 mm

- lens: US9069182B2/embodiment-8
- source: US9069182B2
- example: Embodiment 8
- type: microscope tube lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by OLYMPUS CORPORATION from the patent "Tube lens, imaging optical system and
microscope". It has 6 elements with spherical surfaces only. The focal length is 180 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 14.4.
- Field: image heights up to 15.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 212 | air |  |
| 2 | 51.743 | 11 | 1.56907 / 71.3 | element 1 |
| 3 | -354.9474 | 1 | air |  |
| 4 | 68.456 | 8.9 | 1.43875 / 94.93 | element 2 |
| 5 | infinity | 9.5 | 1.72916 / 54.68 | element 3 |
| 6 | 40.114 | 15.678 | air |  |
| 7 | -34.85 | 5 | 1.6134 / 44.27 | element 4 |
| 8 | -74.841 | 33.902 | air |  |
| 9 | 128.699 | 8.05 | 1.741 / 52.64 | element 5 |
| 10 | -91.221 | 1.275 | air |  |
| 11 | -64.759 | 4.8 | 1.72151 / 29.23 | element 6 |
| 12 | -117.308 | 105.895 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 105.895 | mm | 0.424 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.04 on the side of the image.
