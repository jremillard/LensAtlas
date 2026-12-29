# Endoscope objective, 5 elements, 1 mm

- lens: US4867546A/embodiment-14
- source: US4867546A
- example: Embodiment 14, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 52.98
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 5 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 52.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 52.985 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.5764 | 0.2644 | 1.51633 / 64.15 | element 1 |
| 2 | 0.8576 | 1.4849 | air | asphere |
| 3 | 4.0495 | 0.5887 | 1.5927 / 35.29 | element 2 |
| 4 | -3.11 | 0.015 | air |  |
| 5 | infinity | 0.0017 | air | stop |
| 6 | 2.5394 | 0.5817 | 1.62041 / 60.27 | element 3 |
| 7 | -0.783 | 0.2115 | 1.80518 / 25.43 | element 4 |
| 8 | -1.4395 | 0.7633 | air |  |
| 9 | -2.2144 | 0.2712 | 1.84666 / 23.88 | element 5 |
| 10 | -3.4775 | 0.899494 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -6.762E-02 | -9.8299E-02 |
| 10 | 0 | 2.8784E-01 | -6.3525E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
