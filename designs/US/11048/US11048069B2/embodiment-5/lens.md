# Projection lens, 3 elements, 3.32 mm, f/2.5

- lens: US11048069B2/embodiment-5
- source: US11048069B2
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.32
- f_number: 2.5
- half_field_deg: 7.51
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Three-piece infrared single
wavelength projection lens system". It has 3 elements and 4 aspheric surfaces. The focal length is
3.32 mm at f/2.5, with a half field of 7.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 2 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.515 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | infinity | 0 | air | stop |
| 3 | 2.007 | 0.339 | 1.65 / 21.5 | element 1, asphere |
| 4 | 2.87 | 0.098 | air | asphere |
| 5 | 0.915 | 0.477 | 1.73 / 54.7 | element 2 |
| 6 | 1.068 | 1.195 | air |  |
| 7 | -0.822 | 0.845 | 1.65 / 21.5 | element 3, asphere |
| 8 | -0.801 | 0.6 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.427 | 7.257E-02 | 6.3574E-01 | -3.1342E+00 | 9.2565E+00 | -1.3418E+01 | 7.8435E+00 |
| 4 | 7.6277 | 6.3908E-02 | 1.0942E+00 | -6.5774E+00 | 2.3184E+01 | -4.0105E+01 | 2.8312E+01 |
| 7 | -10.8914 | -3.1655E+00 | 7.6637E+00 | -3.2235E+01 | -2.3306E+02 | 2.1868E+03 | -6.6006E+03 |
| 8 | -1.11397 | -5.7074E-02 | -4.4205E-02 | -1.4866E-01 | 1.7859E+00 | -4.3121E+00 | 3.212E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.32 | mm | 0.0133 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 3.29377). The
  patent means something else, or the number was misread.
