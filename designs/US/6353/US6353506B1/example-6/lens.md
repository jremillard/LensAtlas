# Zoom lens, 14 elements, 7.43 to 21.33 mm, f/2.7 to 3.5

- lens: US6353506B1/example-6
- source: US6353506B1
- example: Example 6 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: infinity
- focal_length_mm: 7.43 to 21.33
- f_number: 2.7 to 3.5
- half_field_deg: 33.2 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens and a camera using the zoom
lens". It has 14 elements and 3 aspheric surfaces. The focal length is 7.43 to 21.33 mm at f/2.7 to
3.5, with a half field of 33.2 to 12.2 degrees. The table gives 7 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d5 | d11 | d12 | d18 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.52 | infinity | 2.7 | 33.2 | 1.4 | 12.8 | 5.498 | 4.552 | 1 | 3.225751 |
| 2 | 12.5 | infinity | not given | not given | 7.25 | 6.95 | 3.155 | 6.895 | 1 | 3.209785 |
| 3 | 21.33 | infinity | 3.5 | 12.2 | 13.1 | 1.1 | 1.335 | 8.715 | 1 | 3.191829 |
| 4 | 7.43 | 240 | not given | not given | 1.4 | 12.8 | 5.498 | 4.212 | 1.34 | 3.227663 |
| 5 | 12.15 | 240 | not given | not given | 7.25 | 6.95 | 3.155 | 6.028 | 1.867 | 3.215408 |
| 6 | 19.87 | 240 | not given | not given | 13.1 | 1.1 | 1.335 | 6.522 | 3.193 | 3.20699 |
| 7 | 10.89 | 240 | not given | not given | 4.05 | 10.15 | 2.08 | 8.126 | 0.844 | 3.21092 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 39.977 | 2.6 | 1.7725 / 49.62 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 22.002 | 2.33 | 1.7725 / 49.62 | element 3 |
| 5 | 49.5 | d5 | air |  |
| 6 | 1000 | 0.03 | 1.50703 / 53.43 | element 4, asphere |
| 7 | 162.601 | 0.97 | 1.8061 / 40.73 | element 5 |
| 8 | 6.689 | 2.87 | air |  |
| 9 | -17.299 | 0.8 | 1.60311 / 60.69 | element 6 |
| 10 | 8.203 | 4.12 | 1.834 / 37.34 | element 7 |
| 11 | -28.59 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 12.249 | 0.03 | 1.50703 / 53.43 | element 8, asphere |
| 14 | 13.21 | 4.44 | 1.58913 / 61.25 | element 9 |
| 15 | -19.759 | 0.1 | air |  |
| 16 | 12.15 | 3.06 | 1.7725 / 49.62 | element 10 |
| 17 | -47.804 | 0.8 | 1.80518 / 25.46 | element 11 |
| 18 | 7.2 | d18 | air |  |
| 19 | -22.913 | 1 | 1.62004 / 36.3 | element 12 |
| 20 | -273.27 | 0.1 | air |  |
| 21 | 14.061 | 3.34 | 1.7433 / 49.22 | element 13 |
| 22 | -36.932 | 0.1 | 1.50703 / 53.43 | element 14 |
| 23 | -25.189 | d23 | air | asphere |
| 24 | infinity | 3.332 | 1.5168 / 64.2 | filters as one block |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.7633E-05 | -1.00557E-06 | 8.70046E-09 | -4.6538E-11 |
| 13 | -4.77319 | 1.2939E-04 | -1.3066E-07 | -1.21202E-07 | 3.2395E-09 |
| 23 | 3.43729 | 2.7881E-04 | -1.81528E-06 | 3.16416E-08 | -4.87685E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.52 | mm | 0.0301 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 12.5 | mm | 0.05 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 21.33 | mm | 0.0853 | printed | Example 6 in text.md |
| f_4 | focal length | position 4 | 7.43 | mm | 0.0297 | printed | Example 6 in text.md |
| f_5 | focal length | position 5 | 12.15 | mm | 0.0486 | printed | Example 6 in text.md |
| f_6 | focal length | position 6 | 19.87 | mm | 0.0795 | printed | Example 6 in text.md |
| f_7 | focal length | position 7 | 10.89 | mm | 0.0436 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space between the last lens and the filter is "arbitrary" in the table; 1 mm is used here.
- Example 3 is the same lens for a far object only, so it is not a file of its own. Examples 4 and 5
  are in LensAtlas as US6525885B2.
- Positions 4 to 7 are for an object 0.3 m away (the text prints "0.3 mm"), position 7 with the
  macro setting of groups 2 and 3. The 0.3 m are taken from the image: with the object that far away
  the image falls on the same place as for far objects, to 0.03 mm. The fourth group moves forward
  for near objects, so the space behind it grows by the same amount.
- The text also prints a macro setting for 0.074 m with f = 10.35. It is left out: its spaces give
  9.60 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
