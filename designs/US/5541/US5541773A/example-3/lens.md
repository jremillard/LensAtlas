# Zoom lens, 5 elements, 39.3 to 87.3 mm, f/3.6 to 8

- lens: US5541773A/example-3
- source: US5541773A
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 3.6 to 8
- half_field_deg: 28.17 to 13.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system". It has 5
elements and 3 aspheric surfaces. The focal length is 39.3 to 87.3 mm at f/3.6 to 8, with a half
field of 28.17 to 13.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.3 | 3.6 | 28.17 | 13.571 | 8.933688 |
| 2 | 58.6 | 5.3 | 20.13 | 6.9828 | 26.369787 |
| 3 | 87.3 | 8 | 13.86 | 2.39 | 53.473935 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.8111 | 2.972 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 22.707 | 4.378 | air |  |
| 3 | 76.6091 | 1.488 | 1.76182 / 26.55 | element 2 |
| 4 | 17.0366 | 4.327 | 1.53172 / 48.9 | element 3 |
| 5 | -13.858 | 1.02 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -35.9097 | 2.8 | 1.58144 / 40.75 | element 4, asphere |
| 8 | -19.1747 | 4.016 | air |  |
| 9 | -10.5833 | 1.5 | 1.617 / 62.79 | element 5, asphere |
| 10 | -136.4889 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3024 | -7.2477E-05 | -4.5871E-07 | -2.8035E-09 | -2.3705E-11 |
| 7 | 0 | 2.8342E-05 | 5.3354E-07 | -4.7826E-09 | 5.1792E-11 |
| 9 | 0 | 3.8979E-05 | -2.6114E-07 | 6.5227E-09 | -1.36E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 0.234 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 0.349 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 58.1257). The
  patent means something else, or the number was misread.
- Misprint corrected: the thickness of surface 4 is printed as 6.327 and taken as 4.327. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
