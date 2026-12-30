# Miniature camera lens, 2 elements, 4.302 mm, f/2.8

- lens: US6927927B2/example-8
- source: US6927927B2
- example: Example 8 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.302
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 4.302 mm at f/2.8.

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
| 1 | infinity | 0.2 | air | stop |
| 2 | 5.093 | 1.567 | 1.53048 / 55.72 | element 1, asphere |
| 3 | -2.006 | 1.436 | air | asphere |
| 4 | -1.882 | 0.605 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -27.566 | 0.3 | air | asphere |
| 6 | infinity | 0.5 | 1.55671 / 58.56 |  |
| 7 | infinity | 0.7342125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.961E-02 | -6.0887E-03 | -1.9423E-02 | -4.3911E-02 |
| 3 | 0 | -8.5382E-03 | -5.8224E-02 | 3.5121E-02 | -1.2013E-02 |
| 4 | 0.8324 | -5.6851E-02 | -2.4185E-01 | 1.1681E-01 | 5.8867E-03 |
| 5 | 105.86 | -6.7211E-02 | -3.5152E-02 | 2.1419E-02 | -2.3739E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.302 | mm | 0.0172 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0026 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
