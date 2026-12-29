# Endoscope objective, 6 elements, 1 mm

- lens: US4867546A/embodiment-1
- source: US4867546A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 52.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 52.502 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.118 | 0.5298 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.6522 | 0.8609 | air |  |
| 3 | infinity | 0.1987 | air | stop |
| 4 | -5.61 | 1.1921 | 1.58913 / 61.11 | element 2 |
| 5 | -1.4817 | 0.1325 | air |  |
| 6 | 197.8841 | 1.1921 | 1.58913 / 61.11 | element 3 |
| 7 | -4.2546 | 0.1325 | air |  |
| 8 | 2.4509 | 1.9868 | 1.618 / 63.38 | element 4 |
| 9 | -2.4826 | 0.4503 | 1.84666 / 23.9 | element 5 |
| 10 | -50.0313 | 0.2181 | air | asphere |
| 11 | 2.5823 | 1.068 | 1.51633 / 64.15 | element 6 |
| 12 | infinity | -0.04775 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 5.8449E-02 | -2.0633E-03 |
| 10 | 0 | 4.9349E-02 | 1.1654E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -1.462 | mm | 0.0117 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
