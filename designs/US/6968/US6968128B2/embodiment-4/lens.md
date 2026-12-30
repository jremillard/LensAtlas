# Zoom lens, 7 elements, 5.02 to 12.01 mm, f/2.88 to 4.67

- lens: US6968128B2/embodiment-4
- source: US6968128B2
- example: Numerical Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.02 to 12.01
- f_number: 2.88 to 4.67
- half_field_deg: 33.7 to 15.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the same". It has
7 elements and 3 aspheric surfaces. The focal length is 5.02 to 12.01 mm at f/2.88 to 4.67, with a
half field of 33.7 to 15.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.02 | 2.88 | 33.7 | 10.76 | 2.43 | 2.7 | 1.557328 |
| 2 | 8.6 | not given | not given | 4.41 | 2.34 | 7.07 | 1.563862 |
| 3 | 12.01 | 4.67 | 15.6 | 1.91 | 2.55 | 11.13 | 1.569305 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.098 | 1.3 | 1.80238 / 40.8 | element 1 |
| 2 | 3.845 | 1.49 | air | asphere |
| 3 | 7.209 | 1.9 | 1.84666 / 23.9 | element 2 |
| 4 | 23.714 | d4 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | 4.095 | 2.2 | 1.7433 / 49.3 | element 3, asphere |
| 7 | -18.137 | 0.2 | air |  |
| 8 | -75.585 | 0.7 | 1.83243 / 23.9 | element 4 |
| 9 | 4.673 | d9 | air | asphere |
| 10 | 34.98 | 1.2 | 1.772499 / 49.6 | element 5 |
| 11 | -55.825 | d11 | air |  |
| 12 | 11.631 | 1.9 | 1.48749 / 70.2 | element 6 |
| 13 | -38.409 | 0.6 | air |  |
| 14 | infinity | 2.61 | 1.51633 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.00189 | 6.23845E-04 | 3.20633E-06 | 1.92007E-08 | -4.78566E-09 |
| 6 | 0.165207 | -6.64943E-04 | 1.05354E-05 | -1.76516E-05 | 7.92638E-07 |
| 9 | 0 | 3.57839E-03 | 6.52624E-04 | -1.37864E-04 | 2.444E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.02 | mm | 0.0201 | printed | Numerical Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 8.6 | mm | 0.0344 | printed | Numerical Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 12.01 | mm | 0.048 | printed | Numerical Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two lost signs corrected: the aspheric terms A6 and A10 of surface 6 are printed as -1.05354E-05
  and -7.92638E-07. With them the light at the edge of the beam misses the focus by 1 to 3 mm. No
  single change repairs this; with both signs turned the light focuses within 0.03 mm at all
  positions. The correction rests on the ray trace alone.
- The table was read by an AI from the text of the patent and traced before it was taken.
