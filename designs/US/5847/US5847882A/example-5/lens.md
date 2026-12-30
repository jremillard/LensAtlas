# Zoom lens, 15 elements, 1 to 19.48 mm, f/1.65 to 3.65

- lens: US5847882A/example-5
- source: US5847882A
- example: Example 5 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.48
- f_number: 1.65 to 3.65
- half_field_deg: 31 to 1.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Rear focusing zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 1 to 19.48 mm at f/1.65 to 3.65, with a half field
of 31 to 1.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 31 | 0.22 | 6.66 | 0.55 | 2.12 | 0.9610048 |
| 2 | 8.08 | not given | not given | 5.2 | 1.68 | 1.94 | 0.73 | 0.9548865 |
| 3 | 19.48 | 3.65 | 1.75 | 6.6 | 0.28 | 0.01 | 2.67 | 0.9622405 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.492 | 0.29 | 1.846659 / 23.8 | element 1 |
| 2 | 7.6 | 0.22 | air |  |
| 3 | 11.946 | 0.74 | 1.603112 / 60.7 | element 2 |
| 4 | -34.062 | 0.05 | air |  |
| 5 | 5.459 | 0.94 | 1.603112 / 60.7 | element 3 |
| 6 | 45.879 | d6 | air |  |
| 7 | 18.34 | 0.15 | 1.882997 / 40.8 | element 4 |
| 8 | 1.431 | 0.5 | air |  |
| 9 | -2.391 | 0.15 | 1.804 / 46.6 | element 5 |
| 10 | 8.122 | 0.21 | air |  |
| 11 | 5.326 | 0.39 | 1.846659 / 23.8 | element 6 |
| 12 | -6.425 | d12 | air |  |
| 13 | infinity | 0.32 | air | stop |
| 14 | 10.085 | 0.74 | 1.638539 / 55.4 | element 7 |
| 15 | -4.741 | 0.05 | air |  |
| 16 | 6.192 | 1.14 | 1.719995 / 50.3 | element 8 |
| 17 | -2.338 | 0.17 | 1.846659 / 23.8 | element 9 |
| 18 | -11.14 | d18 | air |  |
| 19 | -3.115 | 0.52 | 1.846659 / 23.8 | element 10 |
| 20 | -1.961 | 0.17 | 1.603112 / 60.7 | element 11 |
| 21 | 3.973 | d21 | air |  |
| 22 | 8.417 | 0.76 | 1.583126 / 59.4 | element 12 |
| 23 | -3.992 | 0.05 | air |  |
| 24 | 2.907 | 0.15 | 1.846659 / 23.8 | element 13 |
| 25 | 1.605 | 0.1 | air |  |
| 26 | 1.678 | 0.9 | 1.51633 / 64.2 | element 14 |
| 27 | -62.998 | 0.49 | air |  |
| 28 | infinity | 1.07 | 1.51633 / 64.2 | face plate or filter, element 15 |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 8.08 | mm | 0.0323 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 19.48 | mm | 0.0779 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 27 is printed as 62.998. It is taken as -62.998: then all three focal lengths follow within
  0.25 % instead of 3.7 %, the last lens group has its printed focal length of 3.41, and the
  pictures are sharpest over the whole field.
- The labels "D16" (after R10) and "D29" (after R20) are read as D10 and D20.
- The patent gives all lengths relative to the shortest focal length.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0025 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
