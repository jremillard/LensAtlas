# Enlarging lens for printing plates, 7 elements, 100 mm, f/3.5

- lens: US4045127A/embodiment-4
- source: US4045127A
- example: Embodiment 4 in text.md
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

- Object at a distance of 463.04 from surface 1.
- Stop: 12.255 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.438 | 9.03 | 1.6031 / 60.7 | element 1 |
| 2 | 86.163 | 0.323 | air |  |
| 3 | 47.66 | 5.16 | 1.6031 / 60.7 | element 2 |
| 4 | 94.984 | 0.323 | air |  |
| 5 | 31.502 | 2.258 | 1.5927 / 35.3 | element 3 |
| 6 | 16.622 | 3.87 | 1.734 / 51.5 | element 4 |
| 7 | 19.767 | 24.51 | air |  |
| 8 | -19.187 | 2.58 | 1.7495 / 35.2 | element 5 |
| 9 | -90.487 | 5.16 | 1.6385 / 55.4 | element 6 |
| 10 | -27.87 | 1.613 | air |  |
| 11 | -92.546 | 7.418 | 1.757 / 47.9 | element 7 |
| 12 | -36.289 | 79.26089 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4 in text.md |
| fa | focal length of the cemented element, surfaces 5 to 7 |  | 93.6 | mm | 0.3 | printed | Embodiment 4 in text.md |
| f2_over_f1 | focal length of the lenses behind the stop divided by that of the lenses in front of it |  | 1.542 |  | 0.006 | printed | Embodiment 4 in text.md |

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
