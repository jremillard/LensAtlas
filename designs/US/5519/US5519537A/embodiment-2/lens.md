# Projection lens, 5 elements, 135 mm, f/5.6

- lens: US5519537A/embodiment-2
- source: US5519537A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 135
- f_number: 5.6
- half_field_deg: 21.4
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135 mm at f/5.6, with a half
field of 21.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 279.56035 | 3.4 | 1.648497 / 53.03 | element 1 |
| 2 | 61.12351 | 48.19 | air |  |
| 3 | 96.11153 | 12.36 | 1.647693 / 33.84 | element 2 |
| 4 | -159.3889 | 20.36 | air |  |
| 5 | infinity | 5.07 | air | stop |
| 6 | -57.35157 | 21 | 1.755198 / 27.53 | element 3 |
| 7 | 207.92378 | 3.83 | air |  |
| 8 | -92.01524 | 6.06 | 1.620408 / 60.34 | element 4 |
| 9 | -59.14104 | 0.3 | air |  |
| 10 | 295.05825 | 9.43 | 1.589178 / 61.25 | element 5 |
| 11 | -70.99652 | 201.866422 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -120.83 | mm | 0.967 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 93.72 | mm | 0.75 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | 443.27 | mm | 3.55 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 206 | mm | 0.824 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element3` (calculated
  -57.5633), `bf` (calculated 201.866). The patent means something else, or the number was misread.
