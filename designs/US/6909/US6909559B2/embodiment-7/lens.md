# Reproduction lens, 5 elements, 84.285 mm, f/4.95

- lens: US6909559B2/embodiment-7
- source: US6909559B2
- example: Embodiment 7, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 84.285
- f_number: 4.95
- half_field_deg: 19.1
- magnification: -0.23622
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Lens for reading an original, method and
apparatus for reading an original, and image forming apparatus". It has 5 elements and one aspheric
surface. The focal length is 84.285 mm at f/4.95, with a half field of 19.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the column "ne" of the patent. The Abbe number is that
  of the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 403.028 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.667 | 5.777 | 1.71615 / 53.94 | element 1 |
| 2 | 58.075 | 0.1 | air |  |
| 3 | 23.951 | 7.719 | 1.72793 / 37.99 | element 2 |
| 4 | 3743.417 | 1.5 | 1.67764 / 32.17 | element 3 |
| 5 | 12.917 | 8.853 | air |  |
| 6 | infinity | 5.98 | air | stop |
| 7 | -29.479 | 1.5 | 1.69416 / 31.16 | element 4 |
| 8 | -55.585 | 5.28 | air | asphere |
| 9 | -128.284 | 10 | 1.48914 / 70.44 | element 5 |
| 10 | -19.79 | 79.094493 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -8.35253 | 5.89609E-06 | 1.95474E-08 | -4.66956E-11 | 1.51034E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.285 | mm | 0.337 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification, -0.23622, and no object distance. The object distance was
  calculated from it.
