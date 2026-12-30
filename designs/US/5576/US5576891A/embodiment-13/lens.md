# Zoom lens, 7 elements, 39.133 to 101.742 mm, f/4.6 to 9.2

- lens: US5576891A/embodiment-13
- source: US5576891A
- example: Embodiment 13 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.133 to 101.742
- f_number: 4.6 to 9.2
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
1 aspheric surface. The focal length is 39.133 to 101.742 mm at f/4.6 to 9.2, with a half field of
28.4 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 39.133 | 4.6 | 28.4 | 16.51 | 7.277301 |
| 2 | 63.112 | not given | not given | 7.81 | 32.22914 |
| 3 | 101.742 | 9.2 | 12 | 2.5 | 71.82382 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.895 | 2.06 | 1.60342 / 38.01 | element 1 |
| 2 | 36.725 | 2.06 | air |  |
| 3 | -15.791 | 1.5 | 1.883 / 40.8 | element 2 |
| 4 | 21.788 | 5 | 1.58913 / 61.25 | element 3 |
| 5 | -16.774 | 0.36 | air |  |
| 6 | 51.723 | 3.38 | 1.58913 / 61.25 | element 4, asphere |
| 7 | -21.733 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -59.436 | 2.86 | 1.702 / 40.2 | element 5 |
| 10 | -21.012 | 2.61 | air |  |
| 11 | -18.787 | 1.5 | 1.7725 / 49.62 | element 6 |
| 12 | -789.791 | 3.62 | air |  |
| 13 | -17.054 | 1.8 | 1.48749 / 70.44 | element 7 |
| 14 | -41.127 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -1.85517 | -5.32884E-06 | 5.51716E-08 | -6.57451E-10 | 4.62473E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.133 | mm | 0.157 | printed | Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 63.112 | mm | 0.26 | printed | Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 101.742 | mm | 0.407 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- `f_2` is printed as 63.112 and follows as 63.336; the other two focal lengths fit, so a distance
  or this value is doubtful.
- The table was read by an AI from the text of the patent and traced before it was taken.
