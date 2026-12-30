# Infrared projection lens, 3 elements, 4.48 mm, f/2.88

- lens: US11635599B2/embodiment-1
- source: US11635599B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.48
- f_number: 2.88
- half_field_deg: 6.7
- wavelength_um: 0.94
- reading: AI

## Description

An infrared projection lens by Newmax Technology from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements with 6 aspheric surfaces. The focal length is
4.48 mm at f/2.88, with a half field of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength near 0.94 um, calculated from the printed focal
  lengths of the elements. The Abbe number is the printed one.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.43 | air |  |
| 2 | infinity | -0.43 | air | stop |
| 3 | 0.895 | 0.728 | 1.62 / 22.5 | asphere |
| 4 | 2.237 | 0.73 | air | asphere |
| 5 | 5.548 | 0.213 | 1.62 / 22.5 | asphere |
| 6 | 0.433 | 0.609 | air | asphere |
| 7 | -1.976 | 0.53 | 1.62 / 22.5 | asphere |
| 8 | -0.685 | 0.5 | air | asphere |

Materials are index / Abbe number: the index near 0.94 um (calculated, see Notes) and the printed
Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.5338 | -1.6683E-02 | 6.5136E-01 | -8.196E-01 | -5.5711E+00 | 2.7162E+01 | -4.3388E+01 | 2.509E+01 |
| 4 | -127.56 | 9.5327E-01 | -1.9955E+00 | -5.4293E+00 | 3.936E+01 | 6.5879E+01 | -6.3599E+02 | 9.4113E+02 |
| 5 | -400.49 | -2.455E+00 | 1.0158E+01 | -3.3434E+01 | -2.4323E+02 | 1.2839E+03 | 1.3611E+04 | -9.3383E+04 |
| 6 | -0.4424 | -1.9139E+00 | 5.2082E+00 | 2.0762E+02 | -6.7258E+02 | -3.0922E+04 | 3.8295E+05 | -1.4573E+06 |
| 7 | 2.369 | 1.1735E-01 | -1.6228E+00 | -2.8419E+01 | 4.0469E+02 | -1.9696E+03 | 4.4196E+03 | -3.7788E+03 |
| 8 | -0.74157 | -2.283E-01 | 1.1032E+00 | -1.4874E+01 | 5.1534E+01 | -2.5985E+01 | -2.0306E+02 | 3.0789E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0224 | printed | Table 1 and 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Wavelength: the patent calls this an infrared lens for a single wavelength but does not name it.
  The table prints indices at the d line (1.64). The printed focal lengths of the single elements do
  not fit these: over all embodiments they give 1.6200 for 1.64. The indices fit plastics at about
  0.94 um. The lens is written with these calculated indices; with them the printed focal length and
  image distance agree and the lens is sharper.
- The table prints 1.99 mm as focal length of the third lens, the same number as for the first lens.
  The third lens has 1.46 mm; the ratio of the powers and the sharp picture show that only this
  printed focal length is wrong.
- The table was read by an AI from the text of the patent and traced before it was taken.
