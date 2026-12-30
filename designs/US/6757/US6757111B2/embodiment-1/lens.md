# Zoom lens, 7 elements, 5.02 to 14.5 mm, f/2.84 to 5.31

- lens: US6757111B2/embodiment-1
- source: US6757111B2
- example: First embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.02 to 14.5
- f_number: 2.84 to 5.31
- half_field_deg: 30.1 to 10.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 5.02 to 14.5 mm at f/2.84 to 5.31, with a half field of 30.1 to 10.95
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
| 1 | 5.02 | 2.84 | 30.1 | 12 | 4 | 1.346 | 1.0004 |
| 2 | 9.84 | 4.13 | 15.85 | 4.628 | 9.965 | 1.146 | 1.000753 |
| 3 | 14.5 | 5.31 | 10.95 | 1.894 | 15.443 | 1.346 | 1.000549 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.066 | 1.5 | 1.80432 / 40.9 | element 1 |
| 2 | 5.331 | 2.5 | air | asphere |
| 3 | 9.019 | 2.05 | 1.92286 / 20.9 | element 2 |
| 4 | 15.838 | d4 | air |  |
| 5 | infinity | 0.6 | air | stop |
| 6 | 8.187 | 1.8 | 1.5145 / 63.1 | element 3, asphere |
| 7 | -16.3 | 0.2 | air |  |
| 8 | 5.422 | 2.25 | 1.7859 / 43.9 | element 4 |
| 9 | -8.995 | 0.8 | 1.72825 / 28.3 | element 5 |
| 10 | 3.049 | d10 | air |  |
| 11 | 21.331 | 2.5 | 1.58323 / 59.5 | element 6 |
| 12 | -9.849 | d12 | air | asphere |
| 13 | infinity | 1.7 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.642 | 9.228168E-05 | -3.438605E-06 | 3.772979E-07 | -1.120333E-08 |
| 6 | -1.95 | -6.632119E-05 | -1.910034E-05 | 4.364795E-06 | -4.848686E-07 |
| 12 | -3.75 | -1.259369E-05 | -9.450508E-06 | -3.946424E-07 | 4.7E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.02 | mm | 0.0201 | printed | First embodiment in text.md |
| f_2 | focal length | position 2 | 9.84 | mm | 0.0394 | printed | First embodiment in text.md |
| f_3 | focal length | position 3 | 14.5 | mm | 0.058 | printed | First embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes epsilon = 1 + K in its equation; the table here gives K.
- The table was read by an AI from the text of the patent and traced before it was taken.
