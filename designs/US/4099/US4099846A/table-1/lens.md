# Zoom lens, 10 elements, 1 to 1.446 mm, f/3.5

- lens: US4099846A/table-1
- source: US4099846A
- example: Table 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.446
- f_number: 3.5
- half_field_deg: 21.5 to 15.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification lens system". It has
10 elements and 2 aspheric surfaces. The focal length is 1 to 1.446 mm at f/3.5, with a half field
of 21.5 to 15.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d9 | d20 |
|---|---|---|---|---|
| 1 | 1 | 21.5 | 0.847 | 1.51851 |
| 2 | 1.157 | not given | 0.518 | 1.658704 |
| 3 | 1.446 | 15.85 | 0.0999 | 1.916242 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.2115 | 0.095 | 1.72342 / 38 | element 1, asphere |
| 2 | 1.1852 | 0.5181 | air |  |
| 3 | -15.4421 | 0.3173 | 1.61293 / 37 | element 2 |
| 4 | -3.0004 | 0.1322 | air |  |
| 5 | -6.8545 | 0.0826 | 1.7725 / 49.7 | element 3 |
| 6 | 0.9439 | 0.1545 | 1.71736 / 29.5 | element 4 |
| 7 | 1.2252 | 0.2483 | air |  |
| 8 | 1.4981 | 0.1735 | 1.64769 / 33.8 | element 5 |
| 9 | 7.7341 | d9 | air |  |
| 10 | 6.7011 | 0.1025 | 1.60729 / 59.4 | element 6 |
| 11 | -2.7381 | 0.0041 | air |  |
| 12 | 1.0158 | 0.1917 | 1.60311 / 60.7 | element 7 |
| 13 | 2.2543 | 0.2045 | air |  |
| 14 | infinity | 0.062 | air | stop |
| 15 | 1.3796 | 0.2087 | 1.60311 / 60.7 | element 8 |
| 16 | -8.3856 | 0.0574 | air |  |
| 17 | -1.4125 | 0.062 | 1.80518 / 25.4 | element 9 |
| 18 | 1.0237 | 0.0946 | air |  |
| 19 | 10.33 | 0.203 | 1.70154 / 41.1 | element 10 |
| 20 | -0.9233 | d20 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 8.3E-03 | 4.8E-04 |
| 20 | 0 | 6E-02 | -2E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 1.157 | mm | 0.00463 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 1.446 | mm | 0.00578 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two numbers of the last lens have lost a factor of ten: radius R19 is printed as 1.0330 and its
  thickness as 0.0203. Used: 10.330 and 0.203. With both changes the three focal lengths are 1.0000,
  1.1571 and 1.4456, printed 1, 1.157 and 1.446; as printed they are 0.53, 0.59 and 0.69.
- The last value of the space D9 is printed as 0.999. Used: 0.0999; only this gives the long focal
  length.
- Asphere: the coefficient B of surface 20 is printed as 6 x 10^-20. Used: 6 x 10^-2. With it the
  light is four times better focused on the axis than without it. The formula is missing in the text
  (it was a picture); B and C are taken as the factors of y⁴ and y⁶, as in other patents of Canon.
- For a close object (magnification -0.0777) the space D4 is 0.021 instead of 0.1322.
- The table was read by an AI from the text of the patent and traced before it was taken.
