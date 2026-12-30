# Zoom lens, 9 elements, 3.663 to 13.938 mm, f/2.36 to 5.17

- lens: US5644433A/example-2
- source: US5644433A
- example: Example 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 3.663 to 13.938
- f_number: 2.36 to 5.17
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system". It has 9 elements with
spherical surfaces only. The focal length is 3.663 to 13.938 mm at f/2.36 to 5.17. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 18.6 from surface 1.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | d2 | d10 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 3.663 | 2.36 | 6.62 | 23.636 | 1.779 | 3.651672 |
| 2 | 13.938 | 5.17 | 2.877 | 7.445 | 21.713 | 3.699098 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 2.2 | 1.492 / 57.5 | element 1 |
| 2 | 124 | d2 | air |  |
| 3 | 61.444 | 2.5 | 1.847 / 23.8 | element 2 |
| 4 | -61.444 | 0.15 | air |  |
| 5 | 94.052 | 0.7 | 1.773 / 49.6 | element 3 |
| 6 | 10.713 | 2.2 | air |  |
| 7 | -35.234 | 0.7 | 1.755 / 52.3 | element 4 |
| 8 | 11.98 | 0.45 | air |  |
| 9 | 18.255 | 1.77 | 1.847 / 23.8 | element 5 |
| 10 | 75.7 | d10 | air |  |
| 11 | infinity | 0.9 | air | stop |
| 12 | 6.946 | 3.23 | 1.804 / 46.5 | element 6 |
| 13 | -46.406 | 0.459 | air |  |
| 14 | -11.751 | 2.16 | 1.755 / 27.5 | element 7 |
| 15 | 6.417 | 0.451 | air |  |
| 16 | 14.679 | 2.24 | 1.835 / 43 | element 8 |
| 17 | -14.679 | d17 | air |  |
| 18 | 13.783 | 1.83 | 1.517 / 64.2 | element 9 |
| 19 | -27.447 | 0.599652 | air |  |
| 20 | infinity | 3.7 | 1.517 / 64.2 | plane plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.663 | mm | 0.0147 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 13.938 | mm | 0.0558 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is for an object 18.6 mm in front of the first surface, as the patent says. The image
  then lies 3.65 and 3.70 behind the plate; printed is 3.635.
- The table was read by an AI from the text of the patent and traced before it was taken.
