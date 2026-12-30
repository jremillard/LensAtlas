# Camera lens, 3 elements, 5 mm, f/2.8

- lens: US7061695B2/example-3
- source: US7061695B2
- example: Table 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Eastman Kodak Company from the patent "Three element optical system". It has 3
elements and 4 aspheric surfaces. The focal length is 5 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.376075 | 1.2964 | 1.53 / 55.9 | stop, asphere |
| 2 | 2.472313 | 0.2841 | air | asphere |
| 3 | infinity | 0.5129 | air |  |
| 4 | -1.421446 | 0.7083 | 1.59 / 30.8 | element 2 |
| 5 | -3.015075 | 0.0929 | air |  |
| 6 | 3.89411 | 1.8301 | 1.53 / 55.9 | element 3, asphere |
| 7 | -100.1805 | 0.8372 | air | asphere |
| 8 | infinity | 0.406 | 1.517 / 64.2 | plate |
| 9 | infinity | 0.025 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1708289 | 0 | 0 | 0 | 0 |
| 2 | 6.591053 | 9.7584476E-02 | -4.1616868E-01 | 1.1126273E+00 | -8.7165891E-01 |
| 6 | -8.262373 | 2.1889224E-03 | -2.8440338E-04 | 5.8408327E-05 | -2.3654137E-05 |
| 7 | 0 | 4.7131521E-03 | -2.428327E-03 | 2.7429091E-04 | -2.4515189E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 0.025 | mm | 0.05 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens table prints the radii 1.376075 and 2.472313 for surfaces 1 and 2; the list of aspheric
  surfaces gives the curvatures 0.7497196 and 0.4153024, that is 1.333832 and 2.407884. The radii of
  the lens table are used: with them the image lies at the printed distance (0.03 against 0.025 mm)
  and L/f is 1.16, below 1.2 as the text says; with the others the image is 0.24 mm too close and
  L/f is 1.22. Light at the edge of the aperture still misses the focus by 0.25 mm, so the aspheric
  terms may belong to another version.
- The patent gives the focal length only as "about 5 mm".
- The table was read by an AI from the text of the patent and traced before it was taken.
