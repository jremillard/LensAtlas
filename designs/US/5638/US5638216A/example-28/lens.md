# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.62

- lens: US5638216A/example-28
- source: US5638216A
- example: Example 28 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.85 to 2.62
- half_field_deg: 25.2 to 3.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 7.6 mm at f/1.85 to 2.62, with a half field of 25.2 to 3.55
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 25.2 | 0.16 | 2.4 | 1 | 0.9210798 |
| 2 | 2.98 | not given | not given | 1.53 | 1.03 | 0.33 | 1.584201 |
| 3 | 7.6 | 2.62 | 3.55 | 2.34 | 0.22 | 1 | 0.9120527 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.351 | 0.157 | 1.80518 / 25.4 | element 1 |
| 2 | 3.291 | 0.6436 | 1.60311 / 60.7 | element 2 |
| 3 | -15.236 | 0.0314 | air |  |
| 4 | 2.421 | 0.3925 | 1.6935 / 53.2 | element 3 |
| 5 | 4.835 | d5 | air |  |
| 6 | 3.499 | 0.0785 | 1.883 / 40.8 | element 4 |
| 7 | 0.981 | 0.3913 | air |  |
| 8 | -1.422 | 0.0785 | 1.60311 / 60.7 | element 5 |
| 9 | 1.422 | 0.1727 | air |  |
| 10 | 1.944 | 0.2198 | 1.84666 / 23.8 | element 6 |
| 11 | 18.426 | d11 | air |  |
| 12 | infinity | 0.1884 | air | stop |
| 13 | 2.472 | 0.5181 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -3.938 | d14 | air |  |
| 15 | 3.144 | 0.0785 | 1.84666 / 23.8 | element 8 |
| 16 | 1.251 | 0.0286 | air |  |
| 17 | 1.393 | 0.6593 | 1.58313 / 59.4 | element 9 |
| 18 | -2.66 | 0.7378 | air | asphere |
| 19 | infinity | 0.832 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.002521 | -3.042E-02 | -5.987E-03 | 2.808E-03 |
| 18 | 0.1254 | -9.416E-03 | -4.522E-04 | -3.136E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00482 | printed | Example 28 in text.md |
| f_2 | focal length | position 2 | 2.98 | mm | 0.0144 | printed | Example 28 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0366 | printed | Example 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00088 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
