# Endoscope objective, 6 elements, 1 mm, f/2.998

- lens: US4806001A/embodiment-16
- source: US4806001A
- example: Embodiment 16, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.998
- half_field_deg: 60.4
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.998, with a half field of
60.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9663 | 0.3906 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.8272 | 1.007 | air |  |
| 3 | infinity | 0.3906 | 1.53172 / 48.9 |  |
| 4 | infinity | 0.1875 | air |  |
| 5 | 3.0194 | 0.5469 | 1.72825 / 28.46 | element 2 |
| 6 | -2.9267 | 0.1334 | air |  |
| 7 | infinity | 0.2955 | air | stop |
| 8 | 5.6257 | 0.7125 | 1.58913 / 60.97 | element 3 |
| 9 | -0.9698 | 0.3125 | 1.80518 / 25.43 | element 4 |
| 10 | -1.9298 | 0.2068 | air |  |
| 11 | 2.5655 | 0.5469 | 1.6583 / 57.33 | element 5 |
| 12 | -12.9642 | 0.3383 | air |  |
| 13 | -1.2924 | 0.2734 | 1.80518 / 25.43 | element 6, asphere |
| 14 | -4.2008 | 0.3775 | air |  |
| 15 | infinity | 0.7813 | 1.54869 / 45.55 |  |
| 16 | infinity | -0.081998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 2.4015E-02 |
| 13 | 0 | -1.2297E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 1.2469 for the height of the image at 60.398 degrees. The calculated height
  is 1.2074 for an object at infinity and 1.2534 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The F-number is printed as "NNo = 2.998".
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
