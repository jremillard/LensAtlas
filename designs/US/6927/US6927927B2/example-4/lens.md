# Miniature camera lens, 2 elements, 2.374 mm, f/2.8

- lens: US6927927B2/example-4
- source: US6927927B2
- example: Example 4 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.374
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 2.374 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -5.278 | 0.962 | 1.493 / 58.34 | element 1, asphere |
| 3 | -0.786 | 0.913 | air | asphere |
| 4 | -0.591 | 0.778 | 1.493 / 58.34 | element 2, asphere |
| 5 | -0.783 | 0.347 | air | asphere |
| 6 | infinity | 0.3 | 1.55671 / 58.56 |  |
| 7 | infinity | 0.5866886 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -6.813E-01 | 3.0939E+00 | -1.8095E+01 | 2.7086E+01 |
| 3 | 0 | -8.6141E-04 | 1.2975E+00 | -3.9114E+00 | 4.6366E+00 |
| 4 | -0.80344 | 2.0973E-01 | 8.8754E-01 | -1.9835E+00 | 1.2315E+00 |
| 5 | -0.98541 | 4.6878E-02 | 2.8832E-01 | -3.3358E-01 | 1.0235E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.374 | mm | 0.0095 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0029 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
