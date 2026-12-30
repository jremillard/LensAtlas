# Miniature camera lens, 3 elements, 4.046 mm, f/2.8

- lens: US6927927B2/example-14
- source: US6927927B2
- example: Example 14 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.046
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 4.046 mm at f/2.8.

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
| 1 | 5.219 | 1.013 | 1.53048 / 55.72 | element 1, asphere |
| 2 | -64.896 | 0.748 | air | asphere |
| 3 | infinity | 0.5 | air | stop |
| 4 | -4.392 | 1.756 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -0.904 | 0.1 | air | asphere |
| 6 | 20.088 | 0.725 | 1.5834 / 30.23 | element 3, asphere |
| 7 | 1.208 | 1 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.7262819 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.0781 | 8.9349E-03 | 4.7221E-03 | -1.0936E-03 | 2.6309E-04 |
| 2 | -15 | 2.1091E-02 | 6.5881E-03 | -3.1253E-03 | 1.4822E-03 |
| 4 | 1.1386 | -3.6204E-02 | -2.5647E-02 | 6.3204E-02 | -7.0302E-02 |
| 5 | -1.97822 | 2.9364E-02 | -1.0042E-01 | 6.1685E-02 | -1.5831E-02 |
| 6 | -3 | -4.6735E-02 | 6.3444E-03 | 5.7281E-03 | -2.6912E-03 |
| 7 | -7 | -6.001E-02 | 2.4137E-02 | -5.6437E-03 | 4.3112E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.046 | mm | 0.0162 | printed | Example 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
