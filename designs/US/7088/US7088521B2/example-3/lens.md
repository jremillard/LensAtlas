# Zoom lens, 13 elements, 5.88 to 56.58 mm, f/2.88 to 3.12

- lens: US7088521B2/example-3
- source: US7088521B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.88 to 56.58
- f_number: 2.88 to 3.12
- half_field_deg: 29.45 to 3.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 13 elements and one
aspheric surface. The focal length is 5.88 to 56.58 mm at f/2.88 to 3.12, with a half field of 29.45
to 3.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 5.88 | 2.88 | 29.45 | 0.8 | 26.18 | 5.42 | 7.320541 |
| 2 | 28.59 | not given | not given | 19.21 | 6.06 | 4.45 | 11.829956 |
| 3 | 56.58 | 3.12 | 3.35 | 25.06 | 1.92 | 8.63 | 7.11301 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.604 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 28.231 | 3.9 | 1.48749 / 70.2 | element 2 |
| 3 | -289.121 | 0.05 | 1.538207 / 21.1 | element 3 |
| 4 | -699.944 | 0.2 | air |  |
| 5 | 26.806 | 2.7 | 1.772499 / 49.6 | element 4 |
| 6 | 82.319 | d6 | air |  |
| 7 | 41.33 | 0.7 | 1.834 / 37.2 | element 5 |
| 8 | 6.915 | 3.18 | air |  |
| 9 | -24.019 | 0.6 | 1.772499 / 49.6 | element 6 |
| 10 | 24.019 | 0.75 | air |  |
| 11 | 15.542 | 1.8 | 1.92286 / 18.9 | element 7 |
| 12 | 100.016 | d12 | air |  |
| 13 | infinity | 1.4 | air | stop |
| 14 | 9.471 | 2.6 | 1.583126 / 59.4 | element 8, asphere |
| 15 | -67.835 | 0.05 | 1.569872 / 13.3 | element 9 |
| 16 | -93.456 | 2.11 | air |  |
| 17 | 15.304 | 0.6 | 1.761821 / 26.5 | element 10 |
| 18 | 8.013 | 0.82 | air |  |
| 19 | 40.743 | 1.4 | 1.48749 / 70.2 | element 11 |
| 20 | -110.416 | 1.11 | air |  |
| 21 | infinity | d21 | air |  |
| 22 | 18.672 | 2.3 | 1.696797 / 55.5 | element 12 |
| 23 | -14.792 | 0.6 | 1.84666 / 23.9 | element 13 |
| 24 | -47.673 | 2.2 | air |  |
| 25 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0.147049 | -6.69157E-05 | -3.16092E-05 | -8.82016E-05 | 3.00972E-05 | -6.08389E-06 | 5.94624E-07 | -4.75973E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.88 | mm | 0.0235 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 28.59 | mm | 0.114 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 56.58 | mm | 0.226 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The formula of the asphere is a picture in the text. It has even terms B to E and odd terms A′,
  B′, C′. Rays come together if these are the powers 4 to 10 and 3, 5, 7 and k is the conic constant
  itself.
