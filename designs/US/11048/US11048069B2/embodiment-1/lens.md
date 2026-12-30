# Projection lens, 3 elements, 3.33 mm, f/2.4

- lens: US11048069B2/embodiment-1
- source: US11048069B2
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.33
- f_number: 2.4
- half_field_deg: 7.53
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements and 4 aspheric surfaces. The focal length is
3.33 mm at f/2.4, with a half field of 7.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: not marked. Surface 2 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.525 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | |
| 2 | infinity | 0 | air | stop |
| 3 | 2.5 | 0.498 | 1.73 / 54.7 | element 1 |
| 4 | -6.025 | 0.33 | air | |
| 5 | 1.378 | 0.356 | 1.65 / 21.5 | element 2, asphere |
| 6 | 0.93 | 1.121 | air | asphere |
| 7 | -0.992 | 0.649 | 1.65 / 21.5 | element 3, asphere |
| 8 | -0.903 | 0.607 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 5 | -4.6908E+00 | -1.6273E-01 | -8.3129E-01 | 1.4350E+00 | -2.0041E+00 | 9.7192E-02 | 0 |
| 6 | -3.2991E-02 | -9.4015E-01 | -1.4073E+00 | 3.6495E+00 | -5.5030E+00 | 3.6492E+00 | 0 |
| 7 | 2.8181E+00 | -1.4471E+00 | -6.4094E-01 | -3.8229E+01 | 1.1881E+02 | -4.3222E+02 | -2.1819E+03 |
| 8 | 2.7061E-01 | -5.8328E-01 | 2.8911E-01 | 1.1307E-01 | -4.7051E+00 | 1.1598E+01 | -1.3429E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.29788). The
  patent means something else, or the number was misread.
- The row F of the asphere table has only two numbers. They are given to surfaces 7 and 8, where the
  other embodiments have numbers of this size.
