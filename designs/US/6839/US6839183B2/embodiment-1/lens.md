# Wide zoom lens for a digital camera, 4.32-10.3 mm, f/2.80, embodiment 1

- lens: US6839183B2/embodiment-1
- source: US6839183B2
- example: Embodiment 1, table 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.32 to 10.29
- f_number: 2.8
- half_field_deg: 40.33 to 18.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and portable information
terminal device". It has 8 elements and 4 aspheric surfaces. The focal length is 4.32 to 10.29 mm at
f/2.8, with a half field of 40.33 to 18.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.32 | 2.8 | 40.33 | 13.97 | 1.44 | 3.152 | 0.9999971 |
| 2 | 6.64 | not given | not given | 6.47 | 4.74 | 3.021 | 1.000307 |
| 3 | 10.29 | 2.8 | 18.97 | 1.57 | 10.05 | 2.652 | 1.000237 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.154 | 1 | 1.7725 / 49.62 | element 1 |
| 2 | 7.88 | 0.99 | air |  |
| 3 | 13.645 | 1 | 1.7433 / 49.33 | element 2 |
| 4 | 4.995 | 1.74 | air | asphere |
| 5 | 10.39 | 2.42 | 1.74077 / 27.76 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 5.23 | 3.03 | 1.72342 / 37.99 | element 4, asphere |
| 9 | -16.254 | 0.22 | air |  |
| 10 | -12.979 | 0.8 | 1.80518 / 25.46 | element 5 |
| 11 | 4.615 | 0.41 | air |  |
| 12 | 6.515 | 2.8 | 1.5168 / 64.2 | element 6 |
| 13 | -11.233 | d13 | air | asphere |
| 14 | 13.372 | 1.78 | 1.48749 / 70.44 | element 7, asphere |
| 15 | -259.384 | d15 | air |  |
| 16 | infinity | 3.25 | 1.5168 / 64.2 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.01786E-03 | -4.34496E-05 | 2.94761E-06 | -2.24518E-07 | -4.09229E-09 | 8.81736E-10 | -3.03727E-11 | 1.79123E-13 |
| 8 | 0 | -2.84067E-04 | -7.82054E-06 | 2.21489E-07 | -2.28864E-08 | 0 | 0 | 0 | 0 |
| 13 | 0 | 5.01081E-04 | 2.38233E-05 | -1.25684E-06 | 9.83467E-08 | 0 | 0 | 0 | 0 |
| 14 | 0 | -2.40056E-04 | 2.96949E-05 | -2.79945E-06 | 9.56076E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.32 | mm | 0.0173 | printed | Embodiment 1, table 1 in text.md |
| f_2 | focal length | position 2 | 6.64 | mm | 0.0266 | printed | Embodiment 1, table 1 in text.md |
| f_3 | focal length | position 3 | 10.29 | mm | 0.0412 | printed | Embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance from the filter to the image. It comes out as 1.00 mm at
  all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
