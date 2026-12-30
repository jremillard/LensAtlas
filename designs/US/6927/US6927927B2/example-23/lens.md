# Miniature camera lens, 2 elements, 3.795 mm, f/2.9

- lens: US6927927B2/example-23
- source: US6927927B2
- example: Example 23 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.795
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 2 elements
and 4 aspheric surfaces. The focal length is 3.795 mm at f/2.9.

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
| 1 | infinity | 0.15 | air | stop |
| 2 | 1.235 | 0.833 | 1.53048 / 55.72 | element 1, asphere |
| 3 | 2.24 | 1.007 | air | asphere |
| 4 | 5.002 | 1.12 | 1.53048 / 55.72 | element 2, asphere |
| 5 | 3.959 | 0.3 | air | asphere |
| 6 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 7 | infinity | 0.4896682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -5.6326 | 3.3512E-01 | -1.9378E-01 | 1.428E-01 | -1.8959E-02 |
| 3 | 0 | 4.4728E-02 | 3.0295E-01 | -4.8503E-01 | 6.3805E-01 |
| 4 | 0 | -9.2377E-02 | -7.7511E-02 | 9.7891E-02 | -5.7011E-02 |
| 5 | 0 | -6.1335E-02 | -4.8871E-03 | 4.0637E-03 | -1.3823E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.795 | mm | 0.0152 | printed | Example 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints focal length / largest image height = 1.73, so the picture reaches about 2.19 mm
  from the axis.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.00084 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
