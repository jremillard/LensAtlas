# Converter lens, 15 elements, 382.2 mm, f/3.76

- lens: US5627677A/embodiment-1
- source: US5627677A
- example: Embodiment 1, in text.md
- type: converter lens
- elements: 15
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 382.2
- f_number: 3.76
- half_field_deg: 3.2
- magnification: -0.02245
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Nikon Corporation from the patent "Rear conversion lens with vibration-reduction
function". It has 15 elements with spherical surfaces only. The focal length is 382.2 mm at f/3.76,
with a half field of 3.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.5876 um.

## System

- Object at a distance of 17981.4 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 |  |
| 2 | infinity | 0.6 | air |  |
| 3 | 117.215 | 14.4 | 1.49782 | element 1 |
| 4 | 9900.139 | 0.3 | air |  |
| 5 | 121.682 | 16.8 | 1.49782 | element 2 |
| 6 | -409.936 | 4.1 | air |  |
| 7 | -335.168 | 4.7 | 1.7495 | element 3 |
| 8 | 478.702 | 34.72 | air |  |
| 9 | 105.785 | 3.5 | 1.6968 | element 4 |
| 10 | 35.547 | 14.4 | 1.59319 | element 5 |
| 11 | 180.465 | 5.042 | air |  |
| 12 | -13034.117 | 6.6 | 1.80384 | element 6 |
| 13 | -80.574 | 2.3 | 1.58913 | element 7 |
| 14 | 119.999 | 5.1 | air |  |
| 15 | -174.189 | 2.3 | 1.67025 | element 8 |
| 16 | 65.069 | 15.956 | air |  |
| 17 | 147.298 | 7.6 | 1.49782 | element 9 |
| 18 | -71.751 | 2.5 | air |  |
| 19 | -54.416 | 2.3 | 1.80458 | element 10 |
| 20 | -175.616 | 9.4 | air |  |
| 21 | -269.771 | 5.4 | 1.74 | element 11 |
| 22 | -66.843 | 33.6 | air |  |
| 23 | infinity | 2 | 1.5168 |  |
| 24 | infinity | 23.627 | air |  |
| 25 | 262.837 | 4 | 1.54814 | element 12 |
| 26 | -86.751 | 0.2 | air |  |
| 27 | -322.74 | 1.8 | 1.84042 | element 13 |
| 28 | 42.5 | 0.3 | air |  |
| 29 | 39.8 | 6.5 | 1.59507 | element 14 |
| 30 | -163.763 | 3 | air |  |
| 31 | -58.281 | 2 | 1.84042 | element 15 |
| 32 | -235.166 | 62.8952 | air | to the image |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 382.2 | mm | 1.53 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 54.276 | mm | 0.217 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.02245, like the distance of the
  image.
- The space after surface 24 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
