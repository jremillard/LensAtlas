# Zoom lens, 10 elements, 4.5 to 12.9 mm, f/2 to 3.74

- lens: US6728482B2/example-2
- source: US6728482B2
- example: Example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2 to 3.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 10 elements and 5 aspheric surfaces. The focal length is 4.5 to 12.9 mm at
f/2 to 3.74. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 2 | 1.5 | 10.55 | 3.186 | 2.712 | 0.7505965 |
| 2 | 7.9 | 2.85 | 3.42 | 4.249 | 8.555 | 1.724 | 0.7508738 |
| 3 | 12.9 | 3.74 | 1.5 | 1.028 | 13.974 | 1.447 | 0.749325 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.725 | 0.8 | 1.85 / 40.04 | element 1 |
| 2 | 11.351 | 1.2 | air |  |
| 3 | 25.554 | 1.458 | 1.7545 / 51.57 | element 2 |
| 4 | 37.693 | 0.8 | air |  |
| 5 | infinity | 8.2 | 1.84666 / 23.82 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | 97.822 | 0.8 | 1.5251 / 56.38 | element 4 |
| 8 | 5.111 | 0.743 | air | asphere |
| 9 | 6.467 | 2 | 1.84666 / 23.82 | element 5 |
| 10 | 10.975 | d10 | air | asphere |
| 11 | infinity | 0.65 | air | stop |
| 12 | 6.194 | 5.604 | 1.7545 / 51.57 | element 6 |
| 13 | -6.781 | 0.01 | 1.514 / 42.83 | element 7 |
| 14 | -6.781 | 1.183 | 1.84666 / 23.82 | element 8 |
| 15 | 38.043 | d15 | air | asphere |
| 16 | -16.667 | 3.812 | 1.7725 / 49.77 | element 9, asphere |
| 17 | -5.893 | d17 | air | asphere |
| 18 | infinity | 1.5 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.5428275E-04 | -4.2877249E-05 | 1.579397E-07 | -2.0720675E-08 |
| 10 | 0 | -6.4995991E-05 | 1.7094079E-05 | -1.6152162E-08 | 0 |
| 15 | 0 | 1.3775987E-03 | 4.7166979E-05 | 2.0857832E-06 | 2.3951237E-07 |
| 16 | 0 | -2.0963217E-03 | 7.4122201E-05 | -1.1877575E-05 | 5.3768544E-07 |
| 17 | 0 | 8.0770597E-05 | 4.2148914E-06 | 6.0309537E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 7.9 | mm | 0.0316 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 12.9 | mm | 0.0516 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the radius of surface 16 as 16.667. The sign is lost: only with -16.667 do the
  printed focal lengths follow and does the image stay in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
