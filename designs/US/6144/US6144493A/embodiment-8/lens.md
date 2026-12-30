# Zoom lens, 9 elements, 4.12 to 66.48 mm, f/1.65 to 2.84

- lens: US6144493A/embodiment-8
- source: US6144493A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.12 to 66.48
- f_number: 1.65 to 2.84
- half_field_deg: 28.6 to 1.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical low-pass filter and optical apparatus
having the same". It has 9 elements and 3 aspheric surfaces. The focal length is 4.12 to 66.48 mm at
f/1.65 to 2.84, with a half field of 28.6 to 1.95 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.12 | 1.65 | 28.6 | 0.95 | 23.716 | 7.938 | 10.00436 |
| 2 | 66.48 | 2.84 | 1.95 | 23.416 | 1.25 | 8.939 | 9.019752 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.3049 | 1.25 | 1.847 / 23.9 | element 1 |
| 2 | 24.99391 | 4.9 | 1.603 / 31.1 | element 2 |
| 3 | -422.44811 | 0.2 | air |  |
| 4 | 22.00462 | 2.77 | 1.697 / 55.1 | element 3 |
| 5 | 52.79733 | d5 | air |  |
| 6 | 36.64051 | 0.6 | 1.773 / 49.6 | element 4 |
| 7 | 5.72766 | 2.897 | air |  |
| 8 | -11.03929 | 1.5 | 1.53 / 55.5 | element 5 |
| 9 | 9.01249 | 1.06 | air | asphere |
| 10 | 12.47778 | 1.5 | 1.847 / 23.9 | element 6 |
| 11 | 82.7761 | d11 | air |  |
| 12 | infinity | 1.2 | air | stop |
| 13 | 14.31644 | 3.4 | 1.53 / 55.5 | element 7, asphere |
| 14 | -30.92051 | d14 | air |  |
| 15 | 11.08409 | 0.8 | 1.847 / 23.9 | element 8 |
| 16 | 5.18699 | 5.2 | 1.53 / 55.5 | element 9 |
| 17 | -18.46439 | d17 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.491288 | -7.6138E-05 | -6.024942E-06 | 8.03346E-07 | -2.42975E-08 |
| 13 | -0.908186 | -6.54077E-05 | 6.23762E-08 | -2.94373E-09 | -1.30582E-11 |
| 17 | 6.23416 | -2.18108E-05 | 1.14897E-06 | -5.82846E-07 | 1.72059E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.12 | mm | 0.0165 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 66.48 | mm | 0.266 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A6 of surface 9 is printed as "-6024942e-06"; the decimal point is lost,
  -6.024942 x 10^-6 is meant.
- The optical low-pass filter of the patent, a slight waviness on a lens surface, is left out. So is
  the filter in front of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
