# Zoom lens, 12 elements, 1 to 9.51 mm, f/1.4 to 2.6

- lens: US5638216A/example-6
- source: US5638216A
- example: Example 6 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.51
- f_number: 1.4 to 2.6
- half_field_deg: 27.7 to 3.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 1 to 9.51 mm at f/1.4 to 2.6, with a half field of 27.7 to 3.15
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 27.7 | 0.15 | 3.52 | 1 | 0.7982672 |
| 2 | 2.37 | not given | not given | 1.69 | 1.98 | 0.54 | 1.247714 |
| 3 | 9.51 | 2.6 | 3.15 | 3.23 | 0.44 | 1.14 | 0.6539962 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.1279 | 0.1967 | 1.80518 / 25.4 | element 1 |
| 2 | 3.9275 | 0.9016 | 1.60311 / 60.7 | element 2 |
| 3 | -16.4802 | 0.0328 | air |  |
| 4 | 3.0879 | 0.3934 | 1.6968 / 55.5 | element 3 |
| 5 | 5.1475 | d5 | air |  |
| 6 | 3.5208 | 0.1311 | 1.7725 / 49.6 | element 4 |
| 7 | 1.1252 | 0.5082 | air |  |
| 8 | -1.7734 | 0.1311 | 1.6968 / 55.5 | element 5 |
| 9 | 2.4201 | 0.1639 | air |  |
| 10 | 2.6919 | 0.2787 | 1.84666 / 23.8 | element 6 |
| 11 | 35.0345 | d11 | air |  |
| 12 | infinity | 0.3279 | air | stop |
| 13 | 2.3743 | 0.7869 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -4.8312 | 0.0246 | air |  |
| 15 | 6.1492 | 0.377 | 1.65844 / 50.9 | element 8 |
| 16 | -8.9279 | 0.0738 | air |  |
| 17 | -4.6586 | 0.1311 | 1.834 / 37.2 | element 9 |
| 18 | 4.0944 | d18 | air |  |
| 19 | 3.6198 | 0.1311 | 1.84666 / 23.8 | element 10 |
| 20 | 2.0183 | 0.0328 | air |  |
| 21 | 2.2183 | 0.6885 | 1.48749 / 70.2 | element 11 |
| 22 | -3.2654 | 0.0246 | air |  |
| 23 | 3.0467 | 0.3607 | 1.48749 / 70.2 | element 12 |
| 24 | -123.6 | 0.9836 | air |  |
| 25 | infinity | 0.6557 | 1.51633 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.61515E-02 | -1.09657E-03 | 6.96318E-04 | -2.05125E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 2.37 | mm | 0.00948 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 9.51 | mm | 0.038 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 20 and 21 are both printed with the radius 2.0183. With 2.2183 for surface 21 (one digit)
  all three focal lengths follow within 0.1 %, and the light meets well, so it is used.
- The first aspheric term is printed as -1.61515 x 10^2; the lens is only sharp with 10^-2.
- The full field is printed as 5.4°-6.3°; the sister examples have 55.4°, so half of that is used.
- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0011 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
