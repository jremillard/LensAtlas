# Zoom lens, 10 elements, 1 to 15.99 mm, f/1.66 to 3

- lens: US5712733A/example-7
- source: US5712733A
- example: Numerical Example 7 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 15.99
- f_number: 1.66 to 3
- half_field_deg: 30.25 to 2.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 1 aspheric surface. The focal length is 1 to 15.99 mm at f/1.66 to 3, with a half field
of 30.25 to 2.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 30.25 | 0.24 | 5.56 | 2.44 | 1.912519 |
| 2 | 6.03 | not given | not given | 4.17 | 1.63 | 1.05 | 3.309533 |
| 3 | 15.99 | 3 | 2.1 | 5.28 | 0.52 | 2.29 | 2.063166 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.324 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 5.605 | 1.12 | 1.603112 / 60.7 | element 2 |
| 3 | -570.906 | 0.05 | air |  |
| 4 | 5.287 | 0.69 | 1.712995 / 53.8 | element 3 |
| 5 | 14.337 | d5 | air |  |
| 6 | 11.454 | 0.14 | 1.772499 / 49.6 | element 4 |
| 7 | 1.251 | 0.58 | air |  |
| 8 | -3.076 | 0.14 | 1.696797 / 55.5 | element 5 |
| 9 | 3.076 | 0.24 | air |  |
| 10 | 3.012 | 0.36 | 1.84666 / 23.8 | element 6 |
| 11 | 22.652 | d11 | air |  |
| 12 | infinity | 0.26 | air | stop |
| 13 | 4.711 | 1.36 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -2.173 | 0.17 | 1.834 / 37.2 | element 8 |
| 15 | -4.167 | d15 | air |  |
| 16 | 3.347 | 0.19 | 1.84666 / 23.8 | element 9 |
| 17 | 1.938 | 0.02 | air |  |
| 18 | 2.047 | 0.89 | 1.583126 / 59.4 | element 10 |
| 19 | -7.052 | 0.4 | air |  |
| 20 | infinity | 0.79 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 1.163 | -3.933E-03 | -1.294E-04 | 1.228E-04 | 6.586E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 7 in text.md |
| f_2 | focal length | position 2 | 6.03 | mm | 0.0241 | printed | Numerical Example 7 in text.md |
| f_3 | focal length | position 3 | 15.99 | mm | 0.064 | printed | Numerical Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the glass behind surface 13 is printed as "W.36". It is read as 1.36: only so do
  the three focal lengths follow (within 0.24 %).
- The index of the glass of surface 14 is printed as 1.884000 with the Abbe number 37.2. It is taken
  as 1.834, the glass of that Abbe number; with the printed index the focal lengths are up to 9 %
  off.
- All lengths are printed for a focal length of 1 at the wide end.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
