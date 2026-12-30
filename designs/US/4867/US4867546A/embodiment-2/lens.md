# Endoscope objective, 6 elements, 1 mm

- lens: US4867546A/embodiment-2
- source: US4867546A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 59.99
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 59.99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 59.993 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.3984 | 0.5595 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.6778 | 0.9092 | air |  |
| 3 | infinity | 0.2098 | air | stop |
| 4 | -5.5166 | 1.2588 | 1.58913 / 61.11 | element 2 |
| 5 | -1.5634 | 0.1399 | air |  |
| 6 | 29.9814 | 1.2588 | 1.58913 / 61.11 | element 3 |
| 7 | -4.3416 | 0.1399 | air |  |
| 8 | 2.8491 | 2.098 | 1.618 / 63.38 | element 4 |
| 9 | -2.359 | 0.4755 | 1.84666 / 23.9 | element 5 |
| 10 | -148.8749 | 0.2114 | air |  |
| 11 | 1.7587 | 1.1277 | 1.51633 / 64.15 | element 6, asphere |
| 12 | infinity | -0.045041 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 3.5094E-02 | -3.5734E-03 |
| 11 | 0 | -1.1938E-01 | 1.1557E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -1.519 | mm | 0.0122 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 1, A4. The table of this example prints -3.5094E-02. The patent prints
  the same digits in another place as 3.5094E-02. With that the blur on the axis is about 5 times
  smaller, and over the field 1.3 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
