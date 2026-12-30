# Near infrared camera lens, 4 plastic elements, 5.9 mm, f/2.37

- lens: US9013810B2/embodiment-3
- source: US9013810B2
- example: Embodiment 3, in text.md
- type: camera lens, prime
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.9
- f_number: 2.37
- half_field_deg: 35.12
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
- Half field: 35.12 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.22 | 2.26 | 1.53 / 56.0 | element 1, asphere |
| 2 | 4.68 | 0.25 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | -4.37 | 2.07 | 1.53 / 56.0 | element 2, asphere |
| 5 | -2.18 | 1.2 | air | asphere |
| 6 | -1.33 | 2.05 | 1.53 / 56.0 | element 3, asphere |
| 7 | -2.48 | 0.1 | air | asphere |
| 8 | 3.84 | 3.8 | 1.53 / 56.0 | element 4, asphere |
| 9 | 32.19 | 0.72 | air | asphere |
| 10 | infinity | 0.7 | 1.52 / 64.2 | filter |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.55 | 1.52 / 64.2 | filter |
| 13 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -9.6646 | 1.86E-02 | -1.8E-03 | 2.3E-04 | 0 |
| 2 | 0 | 1.4E-03 | 1.39E-02 | -1.03E-02 | 0 |
| 4 | 0 | -1.7E-02 | 4.8E-03 | -1E-02 | 0 |
| 5 | -0.0383 | 9E-03 | -1.9E-04 | 4.6E-05 | 0 |
| 6 | -1.7983 | -9E-03 | -5.8E-03 | 9.2E-04 | 0 |
| 7 | -4.2272 | -2.93E-02 | 3.3E-03 | -3.8E-04 | 1.9E-05 |
| 8 | -4.0391 | -4.7E-03 | 3.7E-04 | -1.1E-05 | 1.3E-07 |
| 9 | 0 | -4.4E-03 | 1.3E-04 | 4.4E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.9 | mm | 0.094 | printed | Embodiment 3 |
| bf | paraxial image distance from the last surface |  | 0.4 | mm | 0.1 | printed | Embodiment 3 |
| f_L1 | focal length of surfaces 1 to 2 alone |  | 30.296 | mm | 0.606 | printed | Embodiment 3 |
| f_L2 | focal length of surfaces 4 to 5 alone |  | 6.255 | mm | 0.125 | printed | Embodiment 3 |
| f_L3 | focal length of surfaces 6 to 7 alone |  | -14.077 | mm | 0.282 | printed | Embodiment 3 |
| f_L4 | focal length of surfaces 8 to 9 alone |  | 7.942 | mm | 0.159 | printed | Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 9 is printed as 1.3E-03. It is read as 1.3E-04, the value of embodiments 1 and 2. As
  printed, light from the edge of the field does not come together.
- The focal length of the table is 5.828 mm, the patent prints 5.9 mm: the indices are printed with
  two decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
