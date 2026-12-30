# Miniature camera lens, 3 elements, 5.413 mm, f/2.8

- lens: US6927927B2/example-16
- source: US6927927B2
- example: Example 16 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.413
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 5.413 mm at f/2.8.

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
| 1 | 3.262 | 1.267 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 20.506 | 0.605 | air | asphere |
| 3 | infinity | 1.011 | air | stop |
| 4 | -2.627 | 1.329 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -1.75 | 0.1 | air | asphere |
| 6 | 6.747 | 1.769 | 1.5834 / 30.23 | element 3, asphere |
| 7 | 2.711 | 0.5 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.9262256 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.76417 | 4.2634E-03 | 7.0946E-04 | 8.3522E-05 | 2.2563E-05 |
| 2 | 12.08 | 7.6363E-03 | -9.6051E-04 | 1.2099E-03 | -3.228E-04 |
| 4 | 0.4778 | 4.658E-03 | -4.859E-02 | 2.9449E-02 | -3.594E-03 |
| 5 | -0.45129 | -3.136E-02 | 9.5481E-03 | -2.1117E-03 | 7.4248E-04 |
| 6 | -0.964124 | -6.0741E-02 | 1.3571E-02 | -9.8325E-04 | -4.9719E-05 |
| 7 | -6.4011 | -1.7861E-02 | 1.654E-04 | 1.1796E-04 | -1.0468E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.413 | mm | 0.0217 | printed | Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.00061 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
