# Camera lens, 6 elements, 100 mm, f/2.88

- lens: US5243468A/embodiment-5
- source: US5243468A
- example: Table 5, Fifth Embodiment in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.88
- half_field_deg: 31.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Wide angle objective lens". It has 6 elements
with spherical surfaces only. The focal length is 100 mm at f/2.88, with a half field of 31.45
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 5.72 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.198 | 8.58 | 1.6968 / 55.6 | element 1 |
| 2 | 57.533 | 4.01 | air |  |
| 3 | -151.349 | 2.86 | 1.59507 / 35.5 | element 2 |
| 4 | 39.481 | 9.87 | 1.74443 / 49.5 | element 3 |
| 5 | -172.004 | 11.44 | air |  |
| 6 | -44.035 | 2.86 | 1.64831 / 33.8 | element 4 |
| 7 | 89.874 | 12.59 | 1.84042 / 43.3 | element 5 |
| 8 | -37.774 | 3.72 | air |  |
| 9 | -26.149 | 4.72 | 1.56883 / 56 | element 6 |
| 10 | -58.521 | 60.00236 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table 5, Fifth Embodiment in text.md |
| f3 | focal length of surfaces 6 to 8 |  | 82 | mm | 0.2 | printed | calculated from the printed ratio -0.537 of radius 6 to this focal length, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the second and the third lens component. The place in this
  space is not printed.
- The patent prints 69.40 for the distance behind the last surface; the table gives 60.00. The focal
  length, the focal length of the third part (82.0), the mean power of the four parts (0.891) and
  the ratio of the air spaces (0.325) all follow from the table as printed. So 69.40 is taken as a
  misprint and not compared.
- Claim 9 repeats this table with 57.33 for radius 2; the description has 57.533.
- The table was read by an AI from the text of the patent and traced before it was taken.
