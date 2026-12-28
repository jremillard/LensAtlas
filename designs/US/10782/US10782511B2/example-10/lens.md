# Wide-angle lens, 2 elements, 0.265 mm, f/3.79

- lens: US10782511B2/example-10
- source: US10782511B2
- example: Example 10, TABLE-US-00036 in text.md
- type: wide-angle lens
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.265
- f_number: 3.79
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Objective optical system, endoscope, and
endoscope system". It has 2 elements with spherical surfaces only. The focal length is 0.265 mm at
f/3.79, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.18 | 1.7682 / 71.79 | element 1 |
| 2 | 0.25 | 0.09 | air |  |
| 3 | infinity | 0.01 | air |  |
| 4 | infinity | 0.25 | 1.521 / 65.13 |  |
| 5 | infinity | 0.01 | air |  |
| 6 | infinity | 0.02 | air | stop |
| 7 | 0.633 | 0.37 | 1.6779 / 54.89 | element 2 |
| 8 | -0.3005 | 0.2054 | air | conic |
| 9 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | -0.033089 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 8 | -1.8984 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.265 | mm | 0.006 | printed | TABLE-US-00036 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.0 deg | 0.198 | mm | 0.006 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  stop, object distance.
