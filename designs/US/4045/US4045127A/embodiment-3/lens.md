# Enlarging lens for printing plates, 7 elements, 100 mm, f/3.5

- lens: US4045127A/embodiment-3
- source: US4045127A
- example: Embodiment 3 in text.md
- type: reproduction lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 25
- magnification: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Enlarging lens system". It has 7
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 25
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 461.39 from surface 1.
- Stop: 12.173 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.506 | 9.212 | 1.6031 / 60.7 | element 1 |
| 2 | 120.873 | 0.329 | air |  |
| 3 | 44.95 | 5.264 | 1.6031 / 60.7 | element 2 |
| 4 | 75.714 | 0.329 | air |  |
| 5 | 34.01 | 2.303 | 1.5927 / 35.3 | element 3 |
| 6 | 17.994 | 3.948 | 1.713 / 53.9 | element 4 |
| 7 | 20.178 | 24.346 | air |  |
| 8 | -20.661 | 2.632 | 1.74 / 31.7 | element 5 |
| 9 | -64.297 | 0.329 | air |  |
| 10 | -62.544 | 5.264 | 1.6516 / 58.7 | element 6 |
| 11 | -30.053 | 1.645 | air |  |
| 12 | -96.008 | 7.567 | 1.757 / 47.9 | element 7 |
| 13 | -37.835 | 79.05685 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| fa | focal length of the cemented element, surfaces 5 to 7 |  | 133.1 | mm | 0.3 | printed | Embodiment 3 in text.md |
| f2_over_f1 | focal length of the lenses behind the stop divided by that of the lenses in front of it |  | 1.36 |  | 0.006 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that it is between the front and the rear lens group. The middle of the space
  is taken.
- The text says that the lens is designed for a magnification of 4. The object distance is not
  printed; it is calculated for 1/4, with the large side in front, where the picture is sharper.
- F-number: this table prints F/2. The text says that the lenses are made for F/3.5, and the opening
  of F/2 would blur the picture by many millimeters, so F/2 looks like a misprint. F/3.5 is used
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
