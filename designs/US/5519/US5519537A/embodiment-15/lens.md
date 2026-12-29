# Projection lens, 5 elements, 135.01 mm, f/5.6

- lens: US5519537A/embodiment-15
- source: US5519537A
- example: Embodiment 15, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 135.01
- f_number: 5.6
- half_field_deg: 21.4
- magnification: -0.0316
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135.01 mm at f/5.6, with a half
field of 21.4 degrees. It is used at a magnification of -0.0316.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4295.285 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.4 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 198.5831 | 3.4 | 1.622994 / 58.12 | element 1 |
| 2 | 56.64689 | 56.64 | air |  |
| 3 | 86.00154 | 8.51 | 1.639803 / 34.57 | element 2 |
| 4 | -199.9863 | 13.72 | air |  |
| 5 | infinity | 13.5 | air | stop |
| 6 | -67.78859 | 10 | 1.805182 / 25.39 | element 3 |
| 7 | 184.9958 | 7.41 | air |  |
| 8 | -133.9877 | 6.08 | 1.617997 / 63.4 | element 4 |
| 9 | -68.32479 | 0.3 | air |  |
| 10 | 1404.788 | 9.45 | 1.712999 / 53.94 | element 5 |
| 11 | -82.25062 | 200.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135.01 | mm | 0.54 | printed | lens table of Embodiment 15 in text.md |
| f_element1 | focal length of element 1 in air |  | -127.88 | mm | 1.02 | printed | lens table of Embodiment 15 in text.md |
| f_element2 | focal length of element 2 in air |  | 94.46 | mm | 0.756 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification of the projection, 31.64, but no object distance. The object
  distance and the last thickness are calculated from it.
