# Eyepiece, 3 elements, 19.01 mm

- lens: US5790313A/embodiment-5
- source: US5790313A
- example: Embodiment 5, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.01
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Eyepiece system". It has 3
elements and one aspheric surface. The focal length is 19.01 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 16 in front of surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.597 | 4.6 | 1.49176 / 57.4 | element 1 |
| 2 | -41.487 | 0.5 | air | asphere |
| 3 | 21.591 | 7.8 | 1.6968 / 55.5 | element 2 |
| 4 | -21.591 | 2 | 1.78472 / 25.7 | element 3 |
| 5 | 500 | 11.841645 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 1.5488E-05 | 6.5653E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.01 | mm | 0.076 | printed | lens table of Embodiment 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 38.53 | mm | 0.308 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the eye: the patent prints ER = 16, the eye relief.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
