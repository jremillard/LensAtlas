# Near infrared camera lens, 4 plastic elements, 5.92 mm, f/2.37

- lens: US9013810B2/embodiment-2
- source: US9013810B2
- example: Embodiment 2, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.92
- f_number: 2.37
- half_field_deg: 35.02
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Hon Hai (Foxconn) for a camera that works in the near infrared, at 815 to 845 nm. All
eight lens surfaces are aspheric.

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
- Half field: 35.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.22 | 2.29 | 1.53 / 56.0 | element 1, asphere |
| 2 | 4.62 | 0.22 | air | asphere |
| 3 | infinity | 0.24 | air | stop |
| 4 | -4.41 | 2.06 | 1.53 / 56.0 | element 2, asphere |
| 5 | -2.19 | 1.22 | air | asphere |
| 6 | -1.33 | 2.04 | 1.53 / 56.0 | element 3, asphere |
| 7 | -2.48 | 0.1 | air | asphere |
| 8 | 3.83 | 3.76 | 1.53 / 56.0 | element 4, asphere |
| 9 | 31.36 | 0.73 | air | asphere |
| 10 | infinity | 0.7 | 1.52 / 64.2 | filter |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.55 | 1.52 / 64.2 | filter |
| 13 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -9.62 | 1.84E-02 | -1.8E-03 | 2.3E-04 | -5.5E-07 |
| 2 | 0 | 1.4E-03 | 1.33E-02 | -1.05E-02 | 4.6E-04 |
| 4 | 0 | -1.71E-02 | 4.7E-03 | -9.8E-03 | -1.7E-04 |
| 5 | -0.0626 | 8.7E-03 | -3.7E-04 | 3.1E-05 | 1.2E-05 |
| 6 | -1.8119 | -9E-03 | -5.7E-03 | 9.4E-04 | 1.8E-06 |
| 7 | -4.2178 | -2.93E-02 | 3.3E-03 | -3.8E-04 | 1.9E-05 |
| 8 | -4.0287 | -4.7E-03 | 3.7E-04 | -1.1E-05 | 1.3E-07 |
| 9 | 4.6121 | -4.4E-03 | 1.3E-04 | 3.6E-08 | -2.2E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.92 | mm | 0.048 | printed | Embodiment 2 |
| bf | paraxial image distance from the last surface |  | 0.4 | mm | 0.1 | printed | Embodiment 2 |
| f_L1 | focal length of surfaces 1 to 2 alone |  | 31.4 | mm | 0.628 | printed | Embodiment 2 |
| f_L2 | focal length of surfaces 4 to 5 alone |  | 6.279 | mm | 0.126 | printed | Embodiment 2 |
| f_L3 | focal length of surfaces 6 to 7 alone |  | -14.276 | mm | 0.286 | printed | Embodiment 2 |
| f_L4 | focal length of surfaces 8 to 9 alone |  | 7.949 | mm | 0.159 | printed | Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the table is 5.883 mm, the patent prints 5.92 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
