# Converter lens, 3 elements, 170.02 mm

- lens: US6271964B1/embodiment-1
- source: US6271964B1
- example: Embodiment 1, in text.md
- type: converter lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 170.02
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A converter lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Close-up attachment lens
for a binocular". It has 3 elements and 2 aspheric surfaces. The focal length is 170.02 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -248 | 4 | 1.72825 / 28.46 | element 1 |
| 2 | 248 | 0.34 | air |  |
| 3 | 321.25 | 6 | 1.49176 / 57.46 | element 2 |
| 4 | -116.206 | 0.2 | air | asphere |
| 5 | 321.25 | 6 | 1.49176 / 57.46 | element 3 |
| 6 | -116.206 | 173.416075 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | -7.35E-09 | -3.5E-12 |
| 6 | 0 | -7.35E-09 | -3.5E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 170.02 | mm | 0.68 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- In use the object is 156.12 in front of surface 1, as printed. That is the front focus, so the
  light leaves the lens parallel.
- Behind the lens are two stops of 16 diameter, one for each side of the binocular, 13.5 beside the
  axis. The patent does not print their distance from the lens.
