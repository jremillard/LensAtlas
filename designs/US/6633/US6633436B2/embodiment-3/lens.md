# Zoom lens for a projector, 12 elements, 36.76 to 43.75 mm, f/2 to 2.2

- lens: US6633436B2/embodiment-3
- source: US6633436B2
- example: Embodiment 3, in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.76 to 43.75
- f_number: 2 to 2.2
- half_field_deg: 23.5 to 20.1
- wavelength_um: 0.5876
- reading: AI

## Description

A bright zoom lens by Canon for a projector with three liquid crystal panels. Six groups: the first
and the last stand still, the four between them move. The first group is negative, so there is room
behind the lens for the prism that joins the red, green and blue pictures. 12 elements, one aspheric
surface.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36.76 | 2 | 23.5 | 9.95 | 9.51 | 1.29 | 10.93 | 0.64 | 0.9423 |
| 2 | 40.25 | not given | not given | 6.33 | 9.47 | 2.48 | 10.1 | 3.95 | 0.924 |
| 3 | 43.75 | 2.2 | 20.1 | 3.19 | 9.41 | 3.72 | 8.95 | 7.06 | 0.9228 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.353 | 3.73 | 1.69948 / 55.5 | element 1 |
| 2 | -169.762 | 0.19 | air |  |
| 3 | 84.551 | 1.6 | 1.49830 / 81.5 | element 2 |
| 4 | 23.562 | 7.69 | air |  |
| 5 | -38.624 | 1.34 | 1.66120 / 50.9 | element 3 |
| 6 | -423.26 | d6 | air |  |
| 7 | -97.262 | 2.18 | 1.77582 / 49.6 | element 4 |
| 8 | -41.993 | 0.19 | air |  |
| 9 | 50.151 | 3.02 | 1.83876 / 37.2 | element 5 |
| 10 | -192.094 | 1.14 | air |  |
| 11 | -49.451 | 1.22 | 1.57795 / 41.5 | element 6 |
| 12 | 2571.083 | d12 | air |  |
| 13 | 46.955 | 3.89 | 1.69948 / 55.5 | element 7 |
| 14 | -61.758 | d14 | air |  |
| 15 | -2083.725 | 0.96 | 1.60678 / 38.0 | element 8 |
| 16 | 24.233 | d16 | air |  |
| 17 | -17.835 | 1.54 | 1.70386 / 30.1 | element 9 |
| 18 | 138.846 | 8.28 | 1.49830 / 81.5 | element 10 |
| 19 | -23.768 | 0.19 | air |  |
| 20 | -132.386 | 6.61 | 1.58522 / 59.4 | element 11 |
| 21 | -34.872 | d21 | air | asphere |
| 22 | 74.977 | 6.06 | 1.74753 / 44.8 | element 12 |
| 23 | -122.769 | 15.36 | air |  |
| 24 | infinity | 37.47 | 1.51805 / 64.1 | prism that joins the three colors |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 1.02205 | 3.71292E-06 | -1.07669E-09 | 2.74411E-11 | -5.70083E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.76 | mm | 0.331 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 40.25 | mm | 0.362 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 43.75 | mm | 0.394 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The word "Stop" stands beside surface 14 in the table, between this surface and the next. The text
  says that the stop belongs to the third group and moves with it, so it is put on surface 14, the
  last one of the group.
- The patent does not print the distance of the image. The last thickness is calculated. It is
  0.942, 0.924 and 0.923 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
- The calculated focal lengths are 36.61, 40.13, 43.65 mm, up to 0.4 percent below the printed ones.
  The reason is not known. The image stays in one place with the table as printed, so nothing was
  changed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent says that its indices are for the d line. In embodiments 1 to 5 they are those of the
  e line (546.1 nm): 1.69948 / 55.5 is the glass that embodiments 9 and 12 print as 1.69680 / 55.5.
  The focal lengths change by less than 0.1 percent with it.
- Doubtful: the asphere as printed is sharp on the axis (0.012 mm at 36.8 mm), so the radius of the
  table, K and A4 are right, but a point at the edge of the picture is blurred by 1.6 mm, against
  0.2 mm in embodiments 1 and 2. A8 or A10 may be misprinted. No single changed sign or power of ten
  repairs it, so nothing was changed. The list of the asphere also repeats the radius, as -34.372;
  the table prints -34.872, and with this one the focal lengths come out.
