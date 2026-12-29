# Zoom lens, 6 elements, 38.9 to 90.501 mm, f/4.27 to 9.93

- lens: US6717741B2/example-2
- source: US6717741B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 90.501
- f_number: 4.27 to 9.93
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens". It has 6 elements and 8 aspheric
surfaces. The focal length is 38.9 to 90.501 mm at f/4.27 to 9.93. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 38.9 | 4.266 | not given | 11.9263 | 7.20394 |
| 2 | 58.836 | 6.453 | not given | 5.397 | 23.778242 |
| 3 | 90.501 | 9.925 | not given | 0.9392 | 50.104761 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.1924 | 1.8 | 1.57099 / 50.8 | element 1, asphere |
| 2 | -144.9096 | 0.1 | air | asphere |
| 3 | 11.4315 | 3.8478 | 1.497 / 81.54 | element 2, asphere |
| 4 | -17.6156 | 0.063 | air |  |
| 5 | 47.8312 | 3 | 1.741 / 52.64 | element 3, asphere |
| 6 | 8.7325 | 1.5 | air |  |
| 7 | infinity | 1.4 | air | stop |
| 8 | 29.339 | 4 | 1.497 / 81.54 | element 4 |
| 9 | -22.3909 | d9 | air | asphere |
| 10 | -21.6688 | 2.55 | 1.84666 / 23.78 | element 5, asphere |
| 11 | -14.9767 | 3.727 | air | asphere |
| 12 | -10.6815 | 1 | 1.804 / 46.57 | element 6, asphere |
| 13 | -62.2204 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 8.8812 | -1.7604E-04 | -2.6124E-06 | 4.367E-08 | -2.127E-10 |
| 2 | 0 | -2.679E-04 | 1.8401E-06 | -1.6242E-08 | 2.4349E-10 |
| 3 | 0 | -2.4599E-04 | 4.0107E-06 | -8.6776E-08 | 6.3694E-10 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 9 | 0 | -1.0211E-04 | 2.2447E-06 | -2.5139E-07 | 5.9558E-09 |
| 10 | -22.809 | -1.8721E-04 | 6.2311E-06 | -5.6663E-08 | 1.7905E-10 |
| 11 | 0 | 8.3867E-05 | 1.4404E-06 | 7.857E-09 | -1.2569E-10 |
| 12 | 0 | 7.7674E-05 | 9.0257E-07 | -6.2499E-09 | 1.0137E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.203 | mm | 0.0288 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 58.836 | mm | 0.235 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.777 | mm | 0.0951 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 90.501 | mm | 0.362 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.103 | mm | 0.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
