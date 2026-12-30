# Endoscope objective, 4 elements, 1 mm

- lens: US4867546A/embodiment-5
- source: US4867546A
- example: Embodiment 5 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 47.212
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 47.212 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 47.212 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.3756 | 0.8621 | 1.883 / 40.78 | element 1, asphere |
| 2 | 2.0517 | 4.8958 | air |  |
| 3 | infinity | 0.8554 | air | stop |
| 4 | 15.98 | 0.969 | 1.6968 / 55.52 | element 2 |
| 5 | -5.9752 | 0.3695 | air |  |
| 6 | 3.4698 | 1.6374 | 1.64 / 60.09 | element 3 |
| 7 | -1.7857 | 0.4926 | 1.84666 / 23.88 | element 4 |
| 8 | -2.9875 | 2.068419 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 4.1951E-03 | 5.2825E-05 |
| 8 | 0 | 1.8885E-02 | 2.4735E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
