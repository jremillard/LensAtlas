# Camera lens, 4 elements, 6.39 mm, f/4.8

- lens: US6747810B2/embodiment-2
- source: US6747810B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.39
- f_number: 4.8
- half_field_deg: 27.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Single focus lens having short
overall length". It has 4 elements and 2 aspheric surfaces. The focal length is 6.39 mm at f/4.8,
with a half field of 27.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.65 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6108 | 1.7 | 1.84666 / 23.8 | element 1 |
| 2 | -13.6108 | 1.3 | air |  |
| 3 | -3.0178 | 0.6 | 1.92286 / 20.9 | element 2 |
| 4 | 24.2458 | 3.7 | 1.816 / 46.6 | element 3 |
| 5 | -3.6787 | 0.25 | air |  |
| 6 | 3.85 | 1.5 | 1.4902 / 57.5 | element 4, asphere |
| 7 | 4.25 | 4.225 | air | asphere |
| 8 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.000136 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | -5.9579 | -7.2378E-03 | 1.8082E-02 | -3.5411E-03 | -9.4281E-04 | -6.0949E-04 | 3.5637E-04 | -5.0158E-06 | -1.3664E-05 |
| 7 | -2.6651 | -1.2304E-02 | 1.7313E-02 | -3.442E-03 | -1.8666E-03 | -7.682E-04 | 9.9373E-04 | -2.8723E-04 | 2.7178E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.39 | mm | 0.0256 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens component.
