# Zoom lens, 10 elements, 1 to 9.56 mm, f/1.84 to 1.97

- lens: US6342973B1/example-2
- source: US6342973B1
- example: Numerical example 2, tables 4 to 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.56
- f_number: 1.84 to 1.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 1 to 9.56 mm at f/1.84 to 1.97. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.84 | 0.186 | 3.182 | 1.241 | 0.533 | 1.012066 |
| 2 | 4.07 | 2.05 | 2.334 | 1.034 | 0.532 | 1.242 | 1.019816 |
| 3 | 9.56 | 1.97 | 3.193 | 0.175 | 1.162 | 0.613 | 1.054746 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.682 | 0.23 | 1.846663 / 23.8 | element 1 |
| 2 | 4.976 | 1.29 | 1.696802 / 55.5 | element 2 |
| 3 | -25.128 | 0.04 | air |  |
| 4 | 4.163 | 0.71 | 1.804199 / 46.5 | element 3 |
| 5 | 10.667 | d5 | air |  |
| 6 | 6.505 | 0.13 | 1.834999 / 43 | element 4 |
| 7 | 1.304 | 0.67 | air |  |
| 8 | -1.578 | 0.13 | 1.622994 / 58.1 | element 5 |
| 9 | 1.977 | 0.4 | 1.846663 / 23.8 | element 6 |
| 10 | 21.98 | d10 | air |  |
| 11 | 2.498 | 0.37 | 1.583129 / 59.5 | element 7, asphere |
| 12 | -14.385 | 0.53 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 3.595 | 0.27 | 1.693504 / 53.3 | element 8, asphere |
| 15 | -10.002 | 0.2 | 1.846663 / 23.8 | element 9 |
| 16 | 2.856 | 0.69 | 1.583129 / 59.5 | element 10 |
| 17 | -2.257 | d17 | air | asphere |
| 18 | infinity | 0.78 | 1.516798 / 64.2 | filter and cover as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -8.77E-03 | -1.005E-02 | 9.58E-03 | -4.64E-03 |
| 14 | 0 | -3.868E-02 | 1.767E-02 | -4.208E-02 | 2.576E-02 |
| 17 | 0 | -3E-04 | -1.305E-02 | 2.785E-02 | -2.738E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical example 2, tables 4 to 6, in text.md |
| f_2 | focal length | position 2 | 4.07 | mm | 0.0163 | printed | Numerical example 2, tables 4 to 6, in text.md |
| f_3 | focal length | position 3 | 9.56 | mm | 0.0382 | printed | Numerical example 2, tables 4 to 6, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide end.
- **Doubtful values:** the traced focal lengths are up to 1.2 % shorter than the printed ones and
  the image moves by up to 0.04 over the zoom range. The table gives thicknesses with two decimals
  only, which explains part of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
