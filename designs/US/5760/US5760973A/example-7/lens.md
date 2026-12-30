# Camera lens, 8 elements, 28.2 mm, f/2.87

- lens: US5760973A/example-7
- source: US5760973A
- example: Example 7 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.2
- f_number: 2.87
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Compact wide-angle lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 28.2 mm at f/2.87, with a half field of 37.1
degrees. The table gives 1 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d14 |
|---|---|---|---|---|
| 1 | 28.2 | 2.87 | 37.1 | 16.78429 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.251 | 1.3 | 1.54814 / 45.8 | element 1, asphere |
| 2 | 37.536 | 0.05 | air |  |
| 3 | 11.759 | 3.39 | 1.72593 / 51.1 | element 2 |
| 4 | -13.236 | 0.8 | 1.75054 / 26.9 | element 3 |
| 5 | -29.401 | 1 | air |  |
| 6 | infinity | 2.3 | air | stop |
| 7 | -9.41 | 0.9 | 1.48749 / 70.4 | element 4 |
| 8 | 101.51 | 0.05 | air |  |
| 9 | 56.392 | 3.5 | 1.8346 / 37.3 | element 5 |
| 10 | -7.615 | 0.8 | 1.79341 / 25.3 | element 6 |
| 11 | -15.887 | 3.1 | air |  |
| 12 | -9.329 | 0.1 | 1.5194 / 52.1 | element 7, asphere |
| 13 | -8.968 | 0.9 | 1.61293 / 37 | element 8 |
| 14 | -18.232 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.8747 | -3.3198E-05 | -6.4326E-07 | 2.2068E-08 | -3.1662E-10 |
| 12 | 0.528 | -9.342E-05 | 1.4922E-06 | -7.0629E-08 | 7.4218E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.2 | mm | 0.113 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 11 is printed as "-15.88.7" and read as -15.887.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.0058 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
