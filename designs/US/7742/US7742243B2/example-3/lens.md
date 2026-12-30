# Projection lens, eight elements, two groups

- lens: US7742243B2/example-3
- source: US7742243B2
- example: Example 3, tables 5 and 6 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21.2
- f_number: 2.46
- half_field_deg: 27.79
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a small projector with a polarizing prism: a negative and a positive group. By
Hon Hai Precision Industry Co., Ltd., from the patent "Projection lens with high resolution and
reduced overall length".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.785 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.051 | 2.41 | 1.5247 / 56.26 | element 1, asphere |
| 2 | 11.667 | 2.202 | air | asphere |
| 3 | 21.439 | 3.004 | 1.806 / 33.2694 | element 2 |
| 4 | 103.82 | 2.701 | air |  |
| 5 | -21.595 | 1.501 | 1.6175 / 48.0786 | element 3 |
| 6 | 20.408 | 2.524 | air |  |
| 7 | 30.179 | 3.302 | 1.6742 / 51.7521 | element 4 |
| 8 | -51.502 | 6.5 | air |  |
| 9 | 41.495 | 2.383 | 1.6987 / 48.9334 | element 5 |
| 10 | -40.266 | 0.918 | air |  |
| 11 | infinity | 11.36 | air | stop |
| 12 | -19.698 | 1.5 | 1.8467 / 23.78 | element 6 |
| 13 | 73.743 | 1.214 | air |  |
| 14 | 153.785 | 10 | 1.5247 / 56.26 | element 7, asphere |
| 15 | -20.171 | 0.2 | air | asphere |
| 16 | 47.879 | 7.871 | 1.6178 / 60.4578 | element 8 |
| 17 | -34.109 | 2 | air |  |
| 18 | infinity | 22 | 1.6477 / 33.8482 | plane plate |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 0.7 | 1.5184 / 61.7 | plane plate |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.7 | 1.523 / 58.57 | plane plate |
| 23 | infinity | 8.012 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.9896 | 1.42E-05 | -8.47E-08 | 3.87E-10 | 7.12E-13 |
| 2 | -0.8105889 | 2.33E-05 | -5.69E-09 | -1.99E-09 | 2.06E-11 |
| 14 | -748.1059 | 2.68E-05 | -1.04E-07 | 1.76E-09 | -4.39E-12 |
| 15 | -0.4196788 | 1.26E-05 | 9.62E-08 | -1.61E-10 | 3.23E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 21.2 | mm | 0.064 | printed | Example 3, tables 5 and 6 in text.md |
| image | distance of the image from the last surface | object at infinity | 8.012 | mm | 0.3 | printed | Example 3, tables 5 and 6 in text.md |
| f1 | focal length of surfaces 1 to 8 |  | -47 | mm | 0.15 | printed | Example 3, tables 5 and 6 in text.md |
| f2 | focal length of surfaces 9 to 17 |  | 31.02 | mm | 0.05 | printed | Example 3, tables 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- For a far screen the image lies 0.2 mm in front of the printed place, which fits a screen about 2
  m away. The patent does not tell the distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
