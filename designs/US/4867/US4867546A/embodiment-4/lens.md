# Endoscope objective, 4 elements, 1 mm

- lens: US4867546A/embodiment-4
- source: US4867546A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8768 | 0.7795 | 1.883 / 40.78 | element 1, asphere |
| 2 | 1.9045 | 4.2438 | air |  |
| 3 | infinity | 0.6058 | air | stop |
| 4 | -18.3568 | 0.8762 | 1.6968 / 55.52 | element 2 |
| 5 | -3.5516 | 0.3341 | air |  |
| 6 | 2.4922 | 1.5367 | 1.64 / 60.09 | element 3 |
| 7 | -1.7814 | 0.4454 | 1.84666 / 23.88 | element 4 |
| 8 | -3.4576 | 1.74137 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 6.3687E-03 | -1.2992E-04 |
| 8 | 0 | 2.2882E-02 | -3.8644E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -3.22 | mm | 0.0258 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
