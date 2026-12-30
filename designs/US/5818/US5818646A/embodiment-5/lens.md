# Zoom lens, embodiment 5

- lens: US5818646A/embodiment-5
- source: US5818646A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 3.03
- half_field_deg: 30.85 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 4 aspheric surfaces. The focal length is 1 to 10 mm at f/1.85 to 3.03, with a half
field of 30.85 to 3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.17 | 2.49 | 1.07 | 0.17 | 0.8541309 |
| 2 | 4.98 | not given | not given | 2.04 | 0.62 | 0.59 | 0.65 | 0.8617164 |
| 3 | 10 | 3.03 | 3.4 | 2.57 | 0.1 | 1.07 | 0.17 | 0.8392695 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.23 | 0.17 | 1.92307 / 18.9 | element 1 |
| 2 | 4.1 | 0.93 | 1.78589 / 44.2 | element 2 |
| 3 | -14.41 | 0.04 | air |  |
| 4 | 3.04 | 0.47 | 1.834 / 37.2 | element 3 |
| 5 | 6.49 | d5 | air |  |
| 6 | 6.32 | 0.12 | 1.88299 / 40.8 | element 4 |
| 7 | 1 | 0.46 | air |  |
| 8 | -1.19 | 0.12 | 1.69679 / 55.5 | element 5 |
| 9 | 1.44 | 0.43 | 1.84665 / 23.8 | element 6 |
| 10 | -8.86 | d10 | air |  |
| 11 | 1.57 | 0.48 | 1.58312 / 59.4 | element 7, asphere |
| 12 | 73.17 | 0.17 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 1.62 | 0.12 | 1.92307 / 18.9 | element 8 |
| 15 | 0.97 | 0.6 | 1.6691 / 55.4 | element 9 |
| 16 | -4.87 | d16 | air | asphere |
| 17 | -8.83 | 0.12 | 1.6935 / 53.2 | element 10, asphere |
| 18 | 3.53 | 0.18 | air | asphere |
| 19 | infinity | 0.85 | 1.51633 / 64.2 | glass block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.446 | 1.002E-02 | -2.497E-03 | 5.984E-03 | -2.711E-03 |
| 16 | -88.72 | -5.452E-03 | 9.315E-02 | -1.741E-01 | 1.682E-01 |
| 17 | -9.867 | 3.615E-02 | -4.941E-03 | 0 | 0 |
| 18 | -47.52 | 1.281E-01 | 4.215E-02 | -7.886E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.01 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 4.98 | mm | 0.05 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.1 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table prints radii and spaces with two decimals only, so the focal lengths agree within 1
  percent and not better.
- The table prints R10 = 8.86. With -8.86 all focal lengths come out as printed, and the other
  examples have a minus sign there, so it is used.
- K of R16 is printed "-8 872e+01", read as -88.72.
- The table was read by an AI from the text of the patent and traced before it was taken.
