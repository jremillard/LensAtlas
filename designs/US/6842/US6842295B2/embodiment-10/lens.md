# Miniature camera lens, 2 elements, 3.62 mm, f/2.8

- lens: US6842295B2/embodiment-10
- source: US6842295B2
- example: Embodiment 10, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens formed of
aperture diaphragm and only two lens components". It has 2 elements and 4 aspheric surfaces. The
focal length is 3.62 mm at f/2.8, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.84928 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1051 | 1.50001 | 1.510812 / 56 | element 1, asphere |
| 2 | 2.1496 | 0.32098 | air | asphere |
| 3 | 1.0771 | 1.2 | 1.510812 / 56 | element 2, asphere |
| 4 | 3.1037 | 2.011292 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.29986 | 1.53798E-02 | 1.21692E-02 | -1.11344E-02 | 2.54928E-03 |
| 2 | -2.51482 | -2.08165E-01 | 8.89807E-02 | -2.55657E-02 | 3.11514E-03 |
| 3 | -2.1877 | -3.37577E-03 | -1.34069E-02 | -6.91941E-03 | 1.09013E-03 |
| 4 | 1.6684 | 1.27685E-01 | -1.17643E-01 | 3.18908E-02 | -3.45215E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | lens table of Embodiment 10 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.011 | mm | 0.00804 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
