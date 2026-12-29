# Zoom lens, 6 elements, 5.97 to 11.25 mm, f/2.95 to 4.24

- lens: US6809878B2/embodiment-2
- source: US6809878B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 11.25
- f_number: 2.95 to 4.24
- half_field_deg: 29.85 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nidec Copal Corporation from the patent "Zoom lens". It has 6 elements and 4 aspheric
surfaces. The focal length is 5.97 to 11.25 mm at f/2.95 to 4.24, with a half field of 29.85 to 16
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.95 | 29.85 | 13.838 | 4.313 | 1.275 | 0.9984745 |
| 2 | 8.9 | 3.63 | 20.1 | 8.614 | 7.044 | 1.475 | 0.9977692 |
| 3 | 11.25 | 4.24 | 16 | 6.752 | 9.625 | 1.275 | 0.9968775 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.066 | 2.2 | 1.84666 / 23.8 | element 1 |
| 2 | -34.975 | 0.7 | 1.7433 / 49.2 | element 2 |
| 3 | 8.191 | d3 | air |  |
| 4 | infinity | 0.6 | air | stop |
| 5 | 17.874 | 1.7 | 1.60602 / 57.4 | element 3, asphere |
| 6 | -13.857 | 0.2 | air | asphere |
| 7 | 5.843 | 2.65 | 1.834 / 37.3 | element 4 |
| 8 | -5.843 | 1 | 1.76182 / 26.6 | element 5 |
| 9 | 3.453 | d9 | air |  |
| 10 | 25.251 | 2.25 | 1.60602 / 57.4 | element 6, asphere |
| 11 | -9.601 | d11 | air | asphere |
| 12 | infinity | 1.7 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -3.049 | -1.380355E-04 | 8.36832E-06 | -4.7182E-07 | 9.42658E-08 |
| 6 | -4.013768 | -2.50034E-05 | 3.50488E-06 | 1.69233E-07 | 1.011E-07 |
| 10 | 1.04988 | -6.14654E-04 | 1.08191E-05 | -3.22999E-07 | -1.08181E-07 |
| 11 | -2.592948 | -3.57413E-04 | 1.2156E-05 | -8.0012E-07 | -6.06779E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.9 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 11.25 | mm | 0.045 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
