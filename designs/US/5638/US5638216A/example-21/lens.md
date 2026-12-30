# Zoom lens, 9 elements, 1 to 9.5 mm, f/1.6 to 2.2

- lens: US5638216A/example-21
- source: US5638216A
- example: Example 21 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.6 to 2.2
- half_field_deg: 31.1 to 3.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 9.5 mm at f/1.6 to 2.2, with a half field of 31.1 to 3.65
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 31.1 | 0.15 | 3.65 | 1.34 | 1.42 | 0.2546976 |
| 2 | 3.22 | not given | not given | 2.28 | 1.52 | 0.68 | 2.07 | 0.2556629 |
| 3 | 9.5 | 2.2 | 3.65 | 3.53 | 0.26 | 1.34 | 1.42 | 0.2516669 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.0709 | 0.1887 | 1.80518 / 25.4 | element 1 |
| 2 | 4.6092 | 1.1132 | 1.60311 / 60.7 | element 2 |
| 3 | -27.1166 | 0.0377 | air |  |
| 4 | 3.5795 | 0.5849 | 1.6935 / 53.2 | element 3 |
| 5 | 7.691 | d5 | air |  |
| 6 | 5.0452 | 0.0943 | 1.883 / 40.8 | element 4 |
| 7 | 1.2947 | 0.5821 | air |  |
| 8 | -2.1578 | 0.0943 | 1.6968 / 55.5 | element 5 |
| 9 | 2.0488 | 0.2075 | air |  |
| 10 | 2.7487 | 0.3396 | 1.84666 / 23.8 | element 6 |
| 11 | -27.2922 | d11 | air |  |
| 12 | infinity | 0.2075 | air | stop |
| 13 | 2.8884 | 0.5849 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -7.7802 | d14 | air |  |
| 15 | 3.1726 | 0.0943 | 1.84666 / 23.8 | element 8 |
| 16 | 1.3771 | 0.7925 | 1.58313 / 59.4 | element 9 |
| 17 | -3.4779 | d17 | air | asphere |
| 18 | infinity | 1 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 1.9535 | -2.3095E-02 | -3.06E-03 | -1.9363E-03 | 4.5636E-04 |
| 17 | -4.7076 | -5.8418E-03 | -2.0602E-03 | -5.3147E-03 | -4.6424E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 21 in text.md |
| f_2 | focal length | position 2 | 3.22 | mm | 0.0129 | printed | Example 21 in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.038 | printed | Example 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last aspheric term of surface 17 is printed as -4.6424 x 10^-3. With 10^-4, as in the sister
  examples 18 to 20, the light meets well in the middle and three times better at the edge of the
  picture at the short end, and the term of surface 13 can stay as printed.
- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0036 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
