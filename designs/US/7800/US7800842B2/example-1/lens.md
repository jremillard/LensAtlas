# Camera lens, 3 elements, 3.84 mm, f/3.2

- lens: US7800842B2/example-1
- source: US7800842B2
- example: Example 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.84
- f_number: 3.2
- half_field_deg: 29.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Panasonic Corporation from the patent "Photography lens". It has 3 elements and 6
aspheric surfaces. The focal length is 3.84 mm at f/3.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.52 | 0.64 | 1.5247 / 56.38 | element 1, asphere |
| 2 | 13.44 | 0.69 | air | asphere |
| 3 | -2.04 | 0.5 | 1.607 / 27.59 | element 2, asphere |
| 4 | 73.03 | 0.35 | air | asphere |
| 5 | 1.238 | 1.04 | 1.5247 / 56.38 | element 3, asphere |
| 6 | 1.781 | 0.5 | air | asphere |
| 7 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.1142 | 4.1923E-02 | 2.8557E-04 | 4.4064E-02 | -9.372E-02 |
| 2 | 0 | 2.2458E-03 | 4.5677E-02 | -1.2494E-01 | 3.0487E-03 |
| 3 | -2.9771 | -4.8174E-02 | 1.0974E-01 | 1.3026E-02 | -2.1438E-01 |
| 4 | 0 | -2.8309E-01 | 5.1797E-01 | -3.2829E-01 | 7.8158E-02 |
| 5 | -4.8469 | -1.1737E-01 | 6.4383E-02 | -1.4339E-02 | 7.7508E-04 |
| 6 | -1.1269 | -1.2645E-01 | 2.5148E-02 | -1.1578E-03 | -3.593E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.84 | mm | 0.0154 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
