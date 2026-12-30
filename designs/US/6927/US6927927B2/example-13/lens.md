# Miniature camera lens, 3 elements, 3.507 mm, f/2.8

- lens: US6927927B2/example-13
- source: US6927927B2
- example: Example 13 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.507
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.507 mm at f/2.8.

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
| 1 | 68.391 | 0.872 | 1.53048 / 55.72 | element 1, asphere |
| 2 | -6.304 | 0.938 | air | asphere |
| 3 | infinity | 0.5 | air | stop |
| 4 | -3.703 | 1.649 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -0.852 | 0.1 | air | asphere |
| 6 | 11.946 | 0.7 | 1.5834 / 30.23 | element 3, asphere |
| 7 | 1.225 | 1 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.7531624 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 50 | 5.6767E-03 | 3.5339E-03 | -1.679E-03 | 1.8541E-04 |
| 2 | 14.652 | 2.9585E-02 | 4.9258E-03 | -6.837E-03 | 2.1683E-03 |
| 4 | 0.4877 | -7.914E-02 | -4.7628E-02 | 4.8397E-02 | -1.1082E-01 |
| 5 | -2 | -1.0074E-02 | -1.0146E-01 | 6.9391E-02 | -2.2979E-02 |
| 6 | 1.1028 | -3.8111E-02 | 4.0875E-03 | 2.779E-03 | -2.4091E-03 |
| 7 | -7 | -4.5478E-02 | 2.0696E-02 | -6.7145E-03 | 6.3538E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.507 | mm | 0.014 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0015 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
