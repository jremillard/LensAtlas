# Zoom lens, 9 elements, 7.13 to 20.77 mm, f/2.06 to 2.7

- lens: US6633437B1/example-4
- source: US6633437B1
- example: Example 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 7.13 to 20.77
- f_number: 2.06 to 2.7
- half_field_deg: 32.55 to 12.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
it". It has 9 elements and 2 aspheric surfaces. The focal length is 7.13 to 20.77 mm at f/2.06 to
2.7, with a half field of 32.55 to 12.35 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.13 | 2.06 | 32.55 | 0.6 | 25.12 | 5.34 | 2.69 | 1.994196 |
| 2 | 8.3 | not given | not given | 2.2 | 20.39 | 5.5 | 3.23 | 1.988554 |
| 3 | 12.17 | not given | not given | 6.77 | 11.16 | 6.37 | 4.64 | 1.994357 |
| 4 | 18.99 | not given | not given | 14 | 4.28 | 8.37 | 6.06 | 1.996595 |
| 5 | 20.77 | 2.7 | 12.35 | 14.75 | 3.04 | 9.61 | 6.35 | 1.990118 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.737 | 3.86 | 1.51633 / 64.1 | element 1 |
| 2 | 1134.099 | d2 | air |  |
| 3 | 39.495 | 1.1 | 1.7495 / 35.3 | element 2 |
| 4 | 11.102 | 4.41 | air |  |
| 5 | -99.295 | 1 | 1.6935 / 53.2 | element 3 |
| 6 | 12.887 | 1.63 | air |  |
| 7 | 15.076 | 2.61 | 1.84666 / 23.9 | element 4 |
| 8 | 49.357 | d8 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | 9.538 | 3.8 | 1.883 / 40.8 | element 5 |
| 11 | 159.782 | 0.2 | air |  |
| 12 | 11.185 | 2.16 | 1.7433 / 49.3 | element 6, asphere |
| 13 | -20.293 | 0.5 | 1.84666 / 23.9 | element 7 |
| 14 | 6.149 | 1.2 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 17.351 | 2 | 1.8061 / 40.7 | element 8, asphere |
| 17 | -100.186 | d17 | air |  |
| 18 | infinity | 3.39 | 1.51633 / 64.1 | element 9 |
| 19 | infinity | d19 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.84152 | -2.8092E-04 | -7.7773E-06 | 1.9751E-07 | -7.0795E-09 |
| 16 | 1.4442 | -5.9997E-05 | 2.5283E-07 | -7.0858E-09 | 4.03E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.13 | mm | 0.0285 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 8.3 | mm | 0.0332 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 12.17 | mm | 0.0487 | printed | Example 4 in text.md |
| f_4 | focal length | position 4 | 18.99 | mm | 0.076 | printed | Example 4 in text.md |
| f_5 | focal length | position 5 | 20.77 | mm | 0.0831 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Abbe number of the eighth lens is printed without its number, ".nu.= 40.7".
- The table was read by an AI from the text of the patent and traced before it was taken.
