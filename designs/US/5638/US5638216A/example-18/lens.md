# Zoom lens, 9 elements, 1 to 9.5 mm, f/1.8

- lens: US5638216A/example-18
- source: US5638216A
- example: Example 18 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.8
- half_field_deg: 32.6 to 3.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 9.5 mm at f/1.8, with a half field of 32.6 to 3.85 degrees. The
table gives 3 positions.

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
| 1 | 1 | 1.8 | 32.6 | 0.15 | 3.87 | 1.19 | 1.3 | 0.2918161 |
| 2 | 3.21 | not given | not given | 2.41 | 1.61 | 0.62 | 1.87 | 0.292586 |
| 3 | 9.5 | 1.8 | 3.85 | 3.74 | 0.28 | 1.19 | 1.3 | 0.2917911 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.039 | 0.32 | 1.80518 / 25.4 | element 1 |
| 2 | 4.6091 | 1.46 | 1.60311 / 60.7 | element 2 |
| 3 | -863.9961 | 0.04 | air |  |
| 4 | 4.084 | 0.78 | 1.6935 / 53.2 | element 3 |
| 5 | 10.4993 | d5 | air |  |
| 6 | 5.8369 | 0.1 | 1.883 / 40.8 | element 4 |
| 7 | 1.3353 | 0.6546 | air |  |
| 8 | -2.4875 | 0.1 | 1.6968 / 55.5 | element 5 |
| 9 | 2.1798 | 0.22 | air |  |
| 10 | 2.8608 | 0.36 | 1.84666 / 23.8 | element 6 |
| 11 | -29.2014 | d11 | air |  |
| 12 | infinity | 0.22 | air | stop |
| 13 | 2.9331 | 0.52 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -8.3634 | d14 | air |  |
| 15 | 3.1747 | 0.1 | 1.84666 / 23.8 | element 8 |
| 16 | 1.3735 | 0.84 | 1.58313 / 59.4 | element 9 |
| 17 | -3.3396 | d17 | air | asphere |
| 18 | infinity | 1.06 | 1.51633 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.76614 | -1.7306E-02 | -4.1836E-04 | -1.4341E-03 | -9.4548E-05 |
| 17 | -2.3941 | -7.3507E-04 | -4.1854E-03 | -1.7938E-04 | -1.1969E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00457 | printed | Example 18 in text.md |
| f_2 | focal length | position 2 | 3.21 | mm | 0.0147 | printed | Example 18 in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.0434 | printed | Example 18 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0018 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
