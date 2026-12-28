# Zoom lens, 15 elements, 12.33 to 58.81 mm, f/2.88 to 4.08

- lens: US7583450B2/example-4
- source: US7583450B2
- example: Example 4 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.33 to 58.81
- f_number: 2.88 to 4.08
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens". It has 15 elements and 5 aspheric
surfaces. The focal length is 12.33 to 58.81 mm at f/2.88 to 4.08. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.33 | 2.88 | not given | 0.84223 | 24.08524 | 8.09555 | 29.58052 |
| 2 | 26.62 | 3.5 | not given | 20.86435 | 9.77242 | 3.06658 | 43.73719 |
| 3 | 58.81 | 4.08 | not given | 43.41045 | 2.15164 | 0.8 | 60.80026 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.2266 | 2.55 | 1.84666 / 23.78 | element 1 |
| 2 | 80.6172 | 6.2616 | 1.56384 / 60.67 | element 2 |
| 3 | infinity | 0.1 | air |  |
| 4 | 52.305 | 5.2077 | 1.60311 / 60.64 | element 3 |
| 5 | 116.6412 | d5 | air |  |
| 6 | 113.5593 | 0.088 | 1.5194 / 51.94 | element 4, asphere |
| 7 | 56.842 | 1.5 | 1.883 / 40.76 | element 5 |
| 8 | 12.042 | 8.7845 | air |  |
| 9 | -23.676 | 1.2 | 1.497 / 81.54 | element 6 |
| 10 | 18.7895 | 6.6093 | 1.64769 / 33.79 | element 7 |
| 11 | -29.8761 | 3.1884 | air |  |
| 12 | -23.7859 | 1.3635 | 1.693 / 53.14 | element 8, asphere |
| 13 | -60.9085 | d13 | air | asphere |
| 14 | infinity | 1.7 | air | stop |
| 15 | 50.0908 | 2.2951 | 1.58913 / 61.14 | element 9 |
| 16 | -140.7841 | 0.15 | air |  |
| 17 | 22.828 | 4.6397 | 1.54814 / 45.79 | element 10 |
| 18 | -44.0128 | 1.0008 | 1.804 / 46.57 | element 11 |
| 19 | 27.3163 | d19 | air |  |
| 20 | 24.8862 | 6.5073 | 1.4965 / 81.53 | element 12, asphere |
| 21 | -50.5293 | 0.15 | air | asphere |
| 22 | 135.3961 | 3.7881 | 1.43875 / 94.93 | element 13 |
| 23 | -44.8085 | 0.15 | air |  |
| 24 | -180.8473 | 1.234 | 1.883 / 40.76 | element 14 |
| 25 | 19.4304 | 11.2743 | 1.497 / 81.54 | element 15 |
| 26 | -27.2992 | d26 | air |  |
| 27 | infinity | 4.6 | 1.51633 / 64.14 |  |
| 28 | infinity | 1.0586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 34.8871 | 3.0812E-05 | -9.6291E-08 | 1.8012E-10 | -2.2992E-13 | -1.4937E-16 |
| 12 | 0.0251 | -3.4769E-05 | 6.1141E-07 | -3.8025E-09 | 1.04E-11 | 0 |
| 13 | -18.7766 | -4.3652E-05 | 5.5882E-07 | -3.6933E-09 | 9.8343E-12 | 0 |
| 20 | 0 | -1.2143E-05 | -7.3098E-09 | 2.7747E-10 | -3.6706E-12 | 0 |
| 21 | 0 | 2.0138E-05 | -3.6119E-08 | 3.7265E-10 | -3.9715E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.33 | mm | 0.0493 | printed | the lens table of Example 4 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.0586 | mm | 0.00617 | printed | the lens table of Example 4 |
| f_2 | focal length | position 2 | 26.62 | mm | 0.106 | printed | the lens table of Example 4 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.0586 | mm | 0.0133 | printed | the lens table of Example 4 |
| f_3 | focal length | position 3 | 58.81 | mm | 0.235 | printed | the lens table of Example 4 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.0586 | mm | 0.0294 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US007583450_Example04P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
