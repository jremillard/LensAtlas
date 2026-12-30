# Zoom lens, 13 elements, 1 to 9.68 mm, f/1.66 to 2.91

- lens: US6674580B2/example-1
- source: US6674580B2
- example: First Numerical Example in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.68
- f_number: 1.66 to 2.91
- half_field_deg: 28.25 to 3.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera using the same". It has
13 elements and 4 aspheric surfaces. The focal length is 1 to 9.68 mm at f/1.66 to 2.91, with a half
field of 28.25 to 3.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 28.25 | 0.13 | 1.58 | 1.22 | 0.53 | 0.8560137 |
| 2 | 5.49 | not given | not given | 2.62 | 0.37 | 0.57 | 1.17 | 0.8565236 |
| 3 | 9.68 | 2.91 | 3.15 | 3.09 | 0.15 | 1.35 | 0.39 | 0.8432784 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.746 | 0.2 | 1.84666 / 23.9 | element 1 |
| 2 | 3.974 | 0.88 | 1.696797 / 55.5 | element 2 |
| 3 | -30.436 | 0.04 | air |  |
| 4 | 3.364 | 0.59 | 1.696797 / 55.5 | element 3 |
| 5 | 7.362 | d5 | air |  |
| 6 | 4.873 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.842 | 0.44 | air |  |
| 8 | -1.166 | 0.27 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 1.368 | 0.35 | 1.84666 / 23.9 | element 6 |
| 10 | -15.923 | d10 | air |  |
| 11 | infinity | 0.17 | air | stop |
| 12 | 1.319 | 0.81 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -4.518 | 0.04 | air | asphere |
| 14 | 1.611 | 0.13 | 1.92286 / 18.9 | element 8 |
| 15 | 1.136 | d15 | air |  |
| 16 | 2.418 | 0.6 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.785 | 0.12 | 1.92286 / 18.9 | element 10 |
| 18 | -2.952 | d18 | air |  |
| 19 | infinity | 0.38 | 1.5168 / 64.2 | element 11 |
| 20 | infinity | 0.15 | 1.55232 / 63.4 | element 12 |
| 21 | infinity | 0.18 | 1.55671 / 58.6 | element 13 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 2.75833 | 2.75389E-01 | -4.78234E-02 | 1.40485E+00 | 6.15468E+00 | -8.31155E+00 |
| 12 | -1.42268 | 1.3232E-02 | 4.66899E-03 | 2.96338E-03 | 4.82698E-03 | 0 |
| 13 | -21.4049 | -6.92318E-03 | 8.55695E-03 | 1.25472E-02 | -2.70422E-05 | 0 |
| 16 | -7.31922 | 3.45944E-02 | 6.98642E-03 | 4.28867E-03 | -5.31229E-02 | 5.64814E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | First Numerical Example in text.md |
| f_2 | focal length | position 2 | 5.49 | mm | 0.022 | printed | First Numerical Example in text.md |
| f_3 | focal length | position 3 | 9.68 | mm | 0.0387 | printed | First Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 5.5233). The
  spaces are printed with two digits only.
- The patent gives all lengths with the shortest focal length as unit; they are entered as mm.
- Misprint corrected: the aspheric term A6 of surface 12 is printed as 4.66899E-02. With it the
  light at the edge of the beam misses the focus by more than the focal length; with E-03 by a few
  hundredths. 4.66899E-03 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
