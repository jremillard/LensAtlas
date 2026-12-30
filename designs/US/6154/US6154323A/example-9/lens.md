# Zoom lens, 5 elements, 39.34 to 101.33 mm, f/4.66 to 9.21

- lens: US6154323A/example-9
- source: US6154323A
- example: Example 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.34 to 101.33
- f_number: 4.66 to 9.21
- half_field_deg: 27.97 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system using a diffractive
optical element". It has 5 elements and 3 aspheric surfaces. The focal length is 39.34 to 101.33 mm
at f/4.66 to 9.21, with a half field of 27.97 to 11.99 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 |
|---|---|---|---|---|---|
| 1 | 39.34 | 4.66 | 27.97 | 12.18031 | 8.780402 |
| 2 | 63.12 | 6.55 | 18.62 | 6.34159 | 29.345557 |
| 3 | 101.33 | 9.21 | 11.99 | 2.7 | 62.224102 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.85682 | 2 | 1.49241 / 57.66 | element 1 |
| 2 | 119.05071 | 2.55923 | air | asphere |
| 3 | -1570.55321 | 1.5 | 1.60342 / 38.03 | element 2 |
| 4 | 12.68943 | 8.73457 | 1.51633 / 64.14 | element 3 |
| 5 | -12.5639 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -37.67224 | 2 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -46.6015 | 0 | air |  |
| 9 | -42.60342 | 5.90749 | air | asphere |
| 10 | -8.64077 | 1.5 | 1.62299 / 58.16 | element 5 |
| 11 | -20.625 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 252.707 | 9.93041E-05 | 6.93327E-07 | -9.60319E-10 | 1.26366E-10 |
| 7 | -26.9383 | 7.45257E-05 | -8.98532E-08 | 1.6618E-08 | 3.96775E-11 |
| 9 | -0.00314969 | 1.10919E-08 | -5.72024E-10 | 4.69244E-12 | 3.85573E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.34 | mm | 0.157 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 63.12 | mm | 0.252 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 101.33 | mm | 0.405 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 100.708). The
  patent means something else, or the number was misread.
- Misprint corrected: the radius of surface 8 is printed as -42.6015 and taken as -46.6015. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
