# Zoom lens for a digital camera with plastic lenses, 6.3-18 mm, f/2.88-4.9, example 5

- lens: US6977778B2/example-5
- source: US6977778B2
- example: Example 5, table 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 17.96
- f_number: 2.88 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Image-taking apparatus". It has 8
elements and 7 aspheric surfaces. The focal length is 6.3 to 17.96 mm at f/2.88 to 4.9. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.88 | 16.298 | 1.771 | 8.65 | 0.5890462 |
| 2 | 10.64 | 3.69 | 7.821 | 10.168 | 6.189 | 0.5886237 |
| 3 | 17.96 | 4.9 | 2.055 | 19.975 | 5.045 | 0.5883642 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25 | 1.8 | 1.53048 / 55.72 | element 1, asphere |
| 2 | 5.668 | 3.2 | air | asphere |
| 3 | 10.359 | 2.4 | 1.84666 / 23.78 | element 2 |
| 4 | 16.5 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.9 | 2.809 | 1.53048 / 55.72 | element 3, asphere |
| 7 | -23.876 | 1.5 | air |  |
| 8 | 22.299 | 1.2 | 1.84666 / 23.78 | element 4 |
| 9 | 6.5 | 1.238 | air |  |
| 10 | 20.417 | 1.545 | 1.53048 / 55.72 | element 5, asphere |
| 11 | -11.254 | d11 | air | asphere |
| 12 | -18.151 | 2.6 | 1.53048 / 55.72 | element 6, asphere |
| 13 | -10.5 | d13 | air | asphere |
| 14 | infinity | 0.5 | 1.54426 / 69.6 | element 7 |
| 15 | infinity | 1 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.7112964E-04 | -1.252671E-05 | 1.3549573E-07 | -2.5161573E-10 |
| 2 | 0 | 9.341633E-05 | -9.4560466E-06 | -6.7396767E-07 | 0 |
| 6 | 0 | -4.6095188E-04 | -1.0681392E-06 | -4.4623091E-07 | 1.7036152E-08 |
| 10 | 0 | 3.8492636E-05 | 1.2038875E-05 | 6.6864313E-07 | 0 |
| 11 | 0 | -2.5929376E-04 | 5.4165267E-07 | 2.8014142E-07 | 0 |
| 12 | 0 | -5.0826613E-04 | 1.9095497E-06 | 6.6285447E-07 | 0 |
| 13 | 0 | -2.4468619E-04 | 1.0737027E-06 | 3.9795014E-07 | 3.0605139E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.0252 | printed | Example 5, table 5 in text.md |
| f_2 | focal length | position 2 | 10.64 | mm | 0.0426 | printed | Example 5, table 5 in text.md |
| f_3 | focal length | position 3 | 17.96 | mm | 0.0718 | printed | Example 5, table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- epsilon in the patent is 1 + K; K here is epsilon - 1 (0 everywhere).
- The last block is the filter and cover plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
