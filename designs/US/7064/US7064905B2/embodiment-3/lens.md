# Camera lens, 3 elements, 5.78 mm, f/2.89

- lens: US7064905B2/embodiment-3
- source: US7064905B2
- example: Embodiment 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.78
- f_number: 2.89
- half_field_deg: 32.05
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nidec Copal Corporation from the patent "Imaging lens". It has 3 elements and 4
aspheric surfaces. The focal length is 5.78 mm at f/2.89, with a half field of 32.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses epsilon = 1 + K for the conic constant.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.707 | 1.05 | 1.48749 / 70.2 | element 1 |
| 3 | 66.631 | 1.229 | air |  |
| 4 | -2.141 | 1.407 | 1.50914 / 56.4 | element 2, asphere |
| 5 | -1.396 | 0.1 | air | asphere |
| 6 | -26.318 | 1.984 | 1.58385 / 30.3 | element 3, asphere |
| 7 | 2.883 | 0.85 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 | filter |
| 9 | infinity | 0.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -5.133764 | -8.5399701E-02 | 1.3753195E-02 | 1.284789E-03 | 7.871367E-04 | -2.7229081E-04 |
| 5 | -1 | 2.5904634E-03 | -2.2936834E-03 | 1.672613E-03 | -1.5153239E-06 | 5.8226132E-06 |
| 6 | 15.93515 | -2.2052877E-02 | 5.7846857E-03 | -6.7977882E-04 | -5.3894679E-06 | 5.3941345E-08 |
| 7 | -8.00312 | -1.7650433E-02 | 1.7537839E-03 | -1.1569205E-04 | 2.3483359E-06 | 4.2411255E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.78 | mm | 0.0231 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.67 | mm | 0.03 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
