# Camera lens, 3 elements, 5 mm, f/2.8

- lens: US7061695B2/example-2
- source: US7061695B2
- example: Table 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Three element optical system". It has 3
elements and 2 aspheric surfaces. The focal length is 5 mm at f/2.8.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.476838 | 1.0756 | 1.497 / 81.6 | stop |
| 2 | 4.122071 | 0.171 | air |  |
| 3 | infinity | 0.8626 | air |  |
| 4 | -0.9384097 | 0.6563 | 1.59 / 30.8 | element 2, asphere |
| 5 | -1.458057 | 0.0989 | air | asphere |
| 6 | 4.379582 | 1.3959 | 1.53 / 55.9 | element 3 |
| 7 | 22.64364 | 1.3088 | air |  |
| 8 | infinity | 0.406 | 1.517 / 64.2 | plate |
| 9 | infinity | 0.025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | 9.0752938E-02 | -7.5719461E-02 | 1.5407556E-01 | -8.9984897E-03 | 1.0958098E-01 | -1.1614418E-01 | -8.8493986E-02 |
| 5 | 0 | 5.8081303E-02 | -1.8125923E-02 | 2.0405245E-02 | 7.5292315E-03 | -2.6990959E-03 | -3.983865E-03 | 1.8216606E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 0.025 | mm | 0.05 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the focal length only as "about 5 mm".
- The table was read by an AI from the text of the patent and traced before it was taken.
