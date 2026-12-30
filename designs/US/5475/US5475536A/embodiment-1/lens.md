# Reproduction lens, 2 elements, 100 mm, f/5

- lens: US5475536A/embodiment-1
- source: US5475536A
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 5
- half_field_deg: 23.5
- magnification: -0.112
- wavelength_um: 0.567
- reading: program

## Description

A reproduction lens by Mahk Co., Ltd. from the patent "Lens system for reading image". It has 2
elements and 3 aspheric surfaces. The focal length is 100 mm at f/5, with a half field of 23.5
degrees. It is used at a magnification of -0.112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 567 nm, see the notes. The Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1012.874 from surface 1.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.562 | 19.534 | 1.59021 / 61.3 | element 1 |
| 2 | 21.691 | 4.603 | air | asphere |
| 3 | infinity | 10.964 | air | stop |
| 4 | 118.509 | 17.048 | 1.49974 / 57.2 | element 2, asphere |
| 5 | 4435.954 | 55.66605 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.404443 | 1.897205E-06 | -4.891763E-10 | -2.075503E-10 | 8.653844E-13 |
| 4 | -155.6516 | 5.287139E-06 | 1.852455E-09 | 1.6396E-12 | 1.070114E-14 |
| 5 | 35443.58 | -5.126227E-06 | 4.634121E-09 | -1.652889E-13 | 1.855124E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.112 but no object distance. The object distance and the
  last thickness are calculated from it.
- Index: The text says that the refractive index is at 567 nm.
