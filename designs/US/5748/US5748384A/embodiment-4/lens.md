# Zoom lens, 8 elements, 29 to 68 mm, f/4

- lens: US5748384A/embodiment-4
- source: US5748384A
- example: Fourth Embodiment in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 68
- f_number: 4
- half_field_deg: 38.2 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 8 elements
and 2 aspheric surfaces. The focal length is 29 to 68 mm at f/4, with a half field of 38.2 to 17.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 4 | 38.2 | 32.72 | 0.99 | 11.97 | 36.94 |
| 2 | 48.37 | 4 | 24.5 | 10.31 | 6.32 | 6.65 | 49.56 |
| 3 | 68 | 4 | 17.7 | 1.2 | 11.44 | 1.52 | 61.72 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.017 | 1.3 | 1.62041 / 60.7 | element 1 |
| 2 | 18.276 | 6.05 | air |  |
| 3 | 40.354 | 0.2 | 1.52249 / 59.8 | thin resin layer, asphere |
| 4 | 29.25 | 3.59 | 1.7552 / 27.5 | element 2 |
| 5 | 50.73 | d5 | air |  |
| 6 | 25.326 | 0.1 | 1.52249 / 59.8 | thin resin layer, asphere |
| 7 | 25.326 | 5.58 | 1.72916 / 54.7 | element 3 |
| 8 | -37.891 | 1.1 | 1.84666 / 23.8 | element 4 |
| 9 | -258.549 | d9 | air |  |
| 10 | infinity | 4.24 | air | stop |
| 11 | -148.524 | 3.5 | 1.76182 / 26.5 | element 5 |
| 12 | -20.119 | 1.1 | 1.66446 / 35.8 | element 6 |
| 13 | 56.878 | d13 | air |  |
| 14 | 137.802 | 3.59 | 1.6968 / 55.5 | element 7 |
| 15 | -29.004 | 1.73 | air |  |
| 16 | -17.464 | 1.1 | 1.84666 / 23.8 | element 8 |
| 17 | -25.628 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.20532E-05 | 3.71259E-08 | -1.13988E-10 | 5.6041E-13 |
| 6 | 0 | -7.76686E-06 | -7.61442E-09 | -6.03861E-11 | 1.17792E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Fourth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 36.94 | mm | 0.174 | printed | Fourth Embodiment in text.md |
| f_2 | focal length | position 2 | 48.37 | mm | 0.193 | printed | Fourth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 49.56 | mm | 0.29022 | printed | Fourth Embodiment in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Fourth Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 61.72 | mm | 0.408 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 10 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
