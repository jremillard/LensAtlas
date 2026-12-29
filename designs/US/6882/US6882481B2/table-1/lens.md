# Microscope objective, 8 elements, 2 mm, NA 1.25

- lens: US6882481B2/table-1
- source: US6882481B2
- example: Table 1
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- numerical_aperture: 1.25
- wavelength_um: 0.5461
- reading: AI

## Description

A microscope objective by Leica Microsystems Inc. from the patent "Optical arrangement for high
power microobjective". It has 8 elements with spherical surfaces only. The focal length is 2 mm, the
numerical aperture on the side of the specimen 1.25. It is an immersion objective.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number from the catalog of the glass maker.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 5.0121.
- Field: image heights up to 0.1.
- Specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.936084 | 4.9991 | 1.855096 / 23.62 | element 1, SFL57 |
| 2 | 5.077138 | 4.5744 | air |  |
| 3 | -1.821953 | 5.7338 | 1.855096 / 23.62 | element 2, SFL57 |
| 4 | 8.9337 | 4.9624 | 1.487937 / 84.47 | element 3, N-FK51 |
| 5 | -4.679245 | 0.0499 | air |  |
| 6 | 77.58103 | 1.9936 | 1.677639 / 32.21 | element 4, SF5 |
| 7 | 6.375041 | 4.8393 | 1.487937 / 84.47 | element 5, N-FK51 |
| 8 | -15.51697 | 9.7941 | air |  |
| 9 | 9.925674 | 3 | 1.59447 / 68.4 | element 6, N-PSK57 |
| 10 | 73.32433 | 0.05 | air |  |
| 11 | 5.809166 | 5.8622 | 1.808316 / 46.5 | element 7, N-LASF44 |
| 12 | 5.209411 | 0.05 | air |  |
| 13 | 1.277184 | 1.6109 | 1.554399 / 63.46 | element 8, N-PSK3 |
| 14 | infinity | 0.16 | 1.518 / 43.1 | oil |
| 15 | infinity | 0.17 | 1.524576 / 59.73 | K5, to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.51 | printed | table or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.17 | mm | 0.0051 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names glasses and prints no indices. The indices are those of the makers' catalogs at
  the e line. N-PSK57 is no longer made. Its data (nd 1.59240, Abbe number 68.40, so 1.59447 at the
  e line) are from an old Schott catalog.
- The patent prints no index for the immersion oil. 1.518 is a usual value.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the patent prints a field with the diameter 0.2.
