# Miniature camera lens, 3 elements, 3.909 mm, f/2.8

- lens: US6927927B2/example-21
- source: US6927927B2
- example: Example 21 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.909
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.909 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.946 | 1.063 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 2.908 | 0.461 | air | asphere |
| 3 | infinity | 0.369 | air | stop |
| 4 | 25.898 | 1.214 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -1.222 | 0.719 | air | asphere |
| 6 | -0.512 | 0.864 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -0.791 | 0.3 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.4897262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.1083E-03 | 8.3355E-03 | -4.3965E-03 | 1.5236E-03 |
| 2 | 0 | 4.8178E-03 | 7.7795E-02 | -1.1808E-01 | 8.2135E-02 |
| 4 | 0 | -6.7192E-02 | 7.5859E-03 | -4.5131E-02 | -1.5867E-03 |
| 5 | 0 | 5.7645E-02 | 6.4121E-03 | -1.2843E-02 | 2.7561E-02 |
| 6 | -0.84851 | 3.4428E-01 | 1.4586E-01 | -1.3119E-01 | 7.1148E-02 |
| 7 | -0.80786 | 1.3217E-01 | 4.5573E-02 | -2.342E-02 | 5.2064E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.909 | mm | 0.0156 | printed | Example 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
