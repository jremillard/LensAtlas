# Zoom lens, 13 elements, 1 to 9.79 mm, f/1.67 to 2.53

- lens: US6674580B2/example-3
- source: US6674580B2
- example: Third Numerical Example in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.79
- f_number: 1.67 to 2.53
- half_field_deg: 30.35 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera using the same". It has
13 elements and 4 aspheric surfaces. The focal length is 1 to 9.79 mm at f/1.67 to 2.53, with a half
field of 30.35 to 3.4 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.67 | 30.35 | 0.14 | 1.72 | 1.12 | 0.57 | 0.5754653 |
| 2 | 5.38 | not given | not given | 2.95 | 0.41 | 0.57 | 1.12 | 0.5729327 |
| 3 | 9.79 | 2.53 | 3.4 | 3.49 | 0.16 | 1.26 | 0.43 | 0.5687625 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.985 | 0.25 | 1.84666 | element 1 |
| 2 | 4.715 | 1.33 | 1.696797 / 55.5 | element 2 |
| 3 | -43.068 | 0.04 | air |  |
| 4 | 3.699 | 0.72 | 1.696797 / 55.5 | element 3 |
| 5 | 7.666 | d5 | air |  |
| 6 | 4.936 | 0.13 | 1.882997 / 40.8 | element 4 |
| 7 | 0.984 | 0.65 | air |  |
| 8 | -1.283 | 0.29 | 1.66532 / 55.4 | element 5, asphere |
| 9 | 1.811 | 0.34 | 1.84666 / 23.9 | element 6 |
| 10 | -16.418 | d10 | air |  |
| 11 | infinity | 0.18 | air | stop |
| 12 | 1.341 | 0.77 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -3.825 | 0.04 | air | asphere |
| 14 | 1.763 | 0.14 | 1.92286 / 18.9 | element 8 |
| 15 | 1.188 | d15 | air |  |
| 16 | 2.385 | 0.58 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.984 | 0.13 | 1.92286 / 18.9 | element 10 |
| 18 | -3.305 | d18 | air |  |
| 19 | infinity | 0.42 | 1.5168 / 64.2 | element 11 |
| 20 | infinity | 0.17 | 1.55232 / 63.4 | element 12 |
| 21 | infinity | 0.2 | 1.55671 / 58.6 | element 13 |
| 22 | infinity | d22 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 2.07795 | 1.68969E-01 | -9.4189E-02 | 3.81082E-01 | 3.02251E+00 | -5.25468E+00 |
| 12 | -1.47258 | 1.10992E-02 | 9.89745E-03 | 3.9233E-03 | 8.06045E-03 | 0 |
| 13 | -15.2663 | -8.44595E-03 | 1.16641E-02 | 2.10138E-02 | -2.19755E-04 | 0 |
| 16 | -6.68992 | 3.81226E-02 | -1.49467E-02 | 8.61184E-04 | 8.12508E-04 | -1.03482E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Third Numerical Example in text.md |
| f_2 | focal length | position 2 | 5.38 | mm | 0.0215 | printed | Third Numerical Example in text.md |
| f_3 | focal length | position 3 | 9.79 | mm | 0.0392 | printed | Third Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths with the shortest focal length as unit; they are entered as mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
