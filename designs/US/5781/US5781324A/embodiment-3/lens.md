# Laser scanning lens, 2 elements, 316.7 mm

- lens: US5781324A/embodiment-3
- source: US5781324A
- example: Embodiment 3, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 316.7
- f_number: not given
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Ricoh Company, Ltd. from the patent "Optical scanning lens and optical
scanner". It has 2 elements with spherical surfaces only. The focal length is 316.7 mm, with a half
field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 39.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -119.706 | 24.989 | 1.5721 | element 1 |
| 2 | -125.241 | 36.409 | air |  |
| 3 | -3754.779 | 24.578 | 1.71117 | element 2 |
| 4 | -236.459 | 339.555107 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 316.7 | mm | 1.27 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 7370.4 | mm | 59 | printed | lens table of Embodiment 3 in text.md |
| f_element2 | focal length of element 2 in air |  | 356.8 | mm | 2.85 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  353.812). The patent means something else, or the number was misread.
