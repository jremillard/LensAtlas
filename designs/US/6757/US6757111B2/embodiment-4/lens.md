# Zoom lens, 7 elements, 5.65 to 16.3 mm, f/2.83 to 5.17

- lens: US6757111B2/embodiment-4
- source: US6757111B2
- example: Fourth embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.65 to 16.3
- f_number: 2.83 to 5.17
- half_field_deg: 31.4 to 11.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 5.65 to 16.3 mm at f/2.83 to 5.17, with a half field of 31.4 to 11.5
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.65 | 2.83 | 31.4 | 13.4 | 4.763 | 1.286 | 0.9993372 |
| 2 | 11.002 | 4.04 | 16.8 | 4.64 | 10.724 | 1.086 | 0.9991798 |
| 3 | 16.3 | 5.17 | 11.5 | 1.373 | 16.285 | 1.286 | 0.9996015 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.036 | 1.4 | 1.80432 / 40.9 | element 1 |
| 2 | 5.459 | 2.3 | air | asphere |
| 3 | 10.375 | 2 | 1.84666 / 23.8 | element 2 |
| 4 | 29.658 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 9.954 | 1.8 | 1.60602 / 57.4 | element 3, asphere |
| 7 | -22.683 | 0.25 | air |  |
| 8 | 6.037 | 2.5 | 1.7859 / 43.9 | element 4 |
| 9 | -8.461 | 0.8 | 1.72825 / 28.3 | element 5 |
| 10 | 3.364 | d10 | air |  |
| 11 | 14.1 | 2.5 | 1.60602 / 57.4 | element 6 |
| 12 | -20.181 | d12 | air | asphere |
| 13 | infinity | 1.7 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.22 | 3.9183E-04 | 6.7725E-06 | -3.5091E-07 | 6.8138E-09 |
| 6 | -2.03604 | -3.3027E-05 | -5.5396E-06 | -3.5091E-07 | 6.8138E-09 |
| 12 | -1 | 1.1533E-04 | -8.5084E-06 | 3.3444E-07 | -4.1E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.65 | mm | 0.0226 | printed | Fourth embodiment in text.md |
| f_2 | focal length | position 2 | 11.002 | mm | 0.044 | printed | Fourth embodiment in text.md |
| f_3 | focal length | position 3 | 16.3 | mm | 0.0652 | printed | Fourth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes epsilon = 1 + K in its equation; the table here gives K.
- The three values of D10 in the table are too small by 0.66 mm (printed 4.103, 10.064, 15.625).
  With 0.66 mm more the three printed lengths from surface 1 to surface 12, the three printed focal
  lengths and a fixed place of the image all follow; as printed none of them does.
- The table was read by an AI from the text of the patent and traced before it was taken.
