# Projection lens, 5 elements, 135.1 mm, f/5.6

- lens: US5519537A/embodiment-7
- source: US5519537A
- example: Embodiment 7, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 135.1
- f_number: 5.6
- half_field_deg: 21.38
- magnification: -0.0316
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135.1 mm at f/5.6, with a half
field of 21.38 degrees. It is used at a magnification of -0.0316.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4301.083 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.38 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 276.09796 | 3.4 | 1.658435 / 50.85 | element 1 |
| 2 | 60.27637 | 46.89 | air |  |
| 3 | 94.55475 | 15.57 | 1.647693 / 33.84 | element 2 |
| 4 | -159.3889 | 20.23 | air |  |
| 5 | infinity | 5.4 | air | stop |
| 6 | -57.09017 | 19 | 1.755198 / 27.53 | element 3 |
| 7 | 207.2843 | 3.72 | air |  |
| 8 | -91.54477 | 6.06 | 1.622994 / 58.12 | element 4 |
| 9 | -58.70194 | 0.3 | air |  |
| 10 | 288.88964 | 9.43 | 1.589178 / 61.25 | element 5 |
| 11 | -70.37761 | 205.1538 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135.1 | mm | 0.54 | printed | lens table of Embodiment 7 in text.md |
| f_element1 | focal length of element 1 in air |  | -117.3 | mm | 0.938 | printed | lens table of Embodiment 7 in text.md |
| f_element2 | focal length of element 2 in air |  | 93.25 | mm | 0.746 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification of the projection, 31.65, but no object distance. The object
  distance and the last thickness are calculated from it.
