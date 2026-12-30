# Miniature camera lens, 3 elements, 2.357 mm, f/2.8

- lens: US6927927B2/example-20
- source: US6927927B2
- example: Example 20 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.357
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 2.357 mm at f/2.8.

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
| 1 | 3.284 | 0.988 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 8.603 | 0.249 | air | asphere |
| 3 | infinity | 0.231 | air | stop |
| 4 | 2.351 | 1 | 1.53048 / 55.72 | element 2, asphere |
| 5 | -0.806 | 0.367 | air | asphere |
| 6 | -0.328 | 0.7 | 1.5834 / 30.23 | element 3, asphere |
| 7 | -0.557 | 0.2 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.3326273 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.239E-02 | -5.1231E-04 | -3.1114E-02 | 2.0505E-02 |
| 2 | 0 | -2.2908E-01 | 1.9307E-01 | -6.6911E-01 | 1.1352E+00 |
| 4 | 0 | -3.1044E-01 | -1.3877E-01 | 5.9855E-01 | -3.4008E+00 |
| 5 | 0 | 1.9846E-01 | 3.4588E-01 | -1.0718E+00 | 2.2259E+00 |
| 6 | -0.85706 | 1.6786E+00 | 7.7941E-01 | -2.1235E+00 | 2.9745E+00 |
| 7 | -0.77975 | 5.1811E-01 | 4.0947E-01 | -4.1631E-01 | 1.9224E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.357 | mm | 0.00943 | printed | Example 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.00073 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
