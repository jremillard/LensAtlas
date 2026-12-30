# Projection lens, 7 elements, 171.6 mm, f/1.24

- lens: US5066113A/embodiment-3
- source: US5066113A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 171.6
- f_number: 1.24
- half_field_deg: 24.7
- magnification: -0.0538
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Nikon Corporation from the patent "Projecting lens". It has 7 elements and 4
aspheric surfaces. The focal length is 171.6 mm at f/1.24, with a half field of 24.7 degrees. It is
used at a magnification of -0.0538.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 3443.164 from surface 1.
- Stop: 19.5 behind surface 6, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.7 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 108.163 | 20 | 1.59142 / 61 | element 1 |
| 2 | 173.737 | 6 | air |  |
| 3 | 147.609 | 8.5 | 1.76859 / 26.3 | element 2 |
| 4 | 98.473 | 12.6 | air |  |
| 5 | 113 | 20 | 1.49354 / 57.2 | element 3, asphere |
| 6 | 136 | 47.4 | air | asphere |
| 7 | 122.785 | 38 | 1.59142 / 61 | element 4 |
| 8 | -116.908 | 7 | 1.79193 / 25.5 | element 5 |
| 9 | -185.583 | 15 | air |  |
| 10 | 790 | 20 | 1.49354 / 57.2 | element 6, asphere |
| 11 | 800 | 58.8 | air | asphere |
| 12 | -80.551 | 7 | 1.62409 / 36.1 | element 7 |
| 13 | infinity | 21 | 1.4349 / 56.3 |  |
| 14 | infinity | 7 | 1.53604 / 51.3 |  |
| 15 | infinity | 0.0002902995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.231E-07 | -2.793E-11 | -7.227E-15 | 9E-19 |
| 6 | 0 | -9.316E-08 | -2.833E-11 | -4.056E-15 | 1E-18 |
| 10 | -3 | 1.781E-07 | -7.941E-12 | 2.876E-16 | -7E-19 |
| 11 | 1 | 3.784E-07 | -2.058E-12 | 6.466E-15 | -4E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 171.6 | mm | 0.686 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the projecting magnification -18.58 and counts from the screen. Here it is
  1/-18.58. The object distance and the last thickness are calculated from it.
- Stop: the text says that the diaphragm is between the first and the second lens group, but this
  embodiment has no number for it. The sixth embodiment, which has nearly the same lens, prints
  19.5 mm behind surface 6.
