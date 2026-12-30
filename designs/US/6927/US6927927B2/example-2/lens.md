# Miniature camera lens, 2 elements, 2.18 mm, f/2.8

- lens: US6927927B2/example-2
- source: US6927927B2
- example: Example 2 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.18
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 2.18 mm at f/2.8.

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
| 2 | 9.321 | 0.98 | 1.53048 / 55.72 | element 1, asphere |
| 3 | -0.765 | 0.46 | air | asphere |
| 4 | -0.52 | 0.7 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -0.835 | 0.3 | air | asphere |
| 6 | infinity | 0.3 | 1.55671 / 58.56 |  |
| 7 | infinity | 0.7986966 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.7522E-01 | 5.3726E+00 | -3.2765E+01 | 5.9362E+01 |
| 3 | 0 | 4.7434E-02 | 9.2517E-01 | -3.9915E+00 | 6.1773E+00 |
| 4 | -0.54691 | 4.51E-01 | -1.2922E+00 | -2.6299E-03 | 6.3532E+00 |
| 5 | -0.69042 | 1.2155E-01 | -2.5827E-01 | 9.6502E-02 | 9.3491E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.18 | mm | 0.00872 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0062 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
