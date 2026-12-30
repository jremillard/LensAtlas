# Miniature camera lens, 3 elements, 3.469 mm, f/2.8

- lens: US6927927B2/example-10
- source: US6927927B2
- example: Example 10 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.469
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.469 mm at f/2.8.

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
| 1 | 2.8 | 1.322 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 1.595 | 0.741 | air | asphere |
| 3 | infinity | 0.442 | air | stop |
| 4 | 5.686 | 1.686 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -1.141 | 0.1 | air | asphere |
| 6 | 18.824 | 1.026 | 1.5834 / 30.23 | element 3, asphere |
| 7 | 2.039 | 1 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.7614022 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.67369 | 2.3941E-02 | -2.4142E-04 | 8.7227E-04 |
| 2 | 1 | 8.3403E-02 | 9.846E-04 | 4.9924E-02 |
| 4 | 0.8973 | -1.1614E-02 | -2.2756E-02 | 8.2323E-03 |
| 5 | -0.7313 | 3.4068E-02 | -1.4733E-02 | 5.6763E-04 |
| 6 | -1 | -4.7058E-02 | -9.0811E-03 | 1.918E-03 |
| 7 | -0.6487 | -8.6078E-02 | 1.4913E-02 | -1.8277E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.469 | mm | 0.0139 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0015 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
