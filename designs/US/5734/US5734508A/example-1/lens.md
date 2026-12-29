# Zoom lens, 16 elements, 24.7 to 116.5 mm, f/3.6 to 5.9

- lens: US5734508A/example-1
- source: US5734508A
- example: Example 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 116.5
- f_number: 3.6 to 5.9
- half_field_deg: 42.1 to 10.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "High-magnification wide-angle zoom lens". It has
16 elements and 2 aspheric surfaces. The focal length is 24.7 to 116.5 mm at f/3.6 to 5.9, with a
half field of 42.1 to 10.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 3.6 | 42.1 | 1.967 | 14.0919 | 5.7066 | 39.3381 |
| 2 | 50 | 4.68 | not given | 17.5864 | 6.7887 | 2.2679 | 56.9369 |
| 3 | 116.5 | 5.9 | 10.15 | 36.3302 | 0.9512 | 0.7991 | 76.0792 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 176.802 | 1.8 | 1.86074 / 23 | element 1 |
| 2 | 65.95 | 8.3 | 1.713 / 53.9 | element 2 |
| 3 | 1066.144 | 0.1 | air |  |
| 4 | 51.972 | 6.1 | 1.77279 / 49.5 | element 3 |
| 5 | 147.189 | d5 | air |  |
| 6 | 245.722 | 0.03 | 1.49521 / 56.3 | element 4, asphere |
| 7 | 107 | 1.77 | 1.84042 / 43.4 | element 5 |
| 8 | 13.685 | 6.05 | air |  |
| 9 | -29.385 | 1.6 | 1.84042 / 43.4 | element 6 |
| 10 | 26.162 | 2.3 | 1.68893 / 31.1 | element 7 |
| 11 | 69.447 | 0.1 | air |  |
| 12 | 32.815 | 5.6 | 1.7552 / 27.6 | element 8 |
| 13 | -22.698 | 0.8 | air |  |
| 14 | -18.278 | 1.6 | 1.77279 / 49.5 | element 9 |
| 15 | -65.05 | d15 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 37.92 | 3.3 | 1.5168 / 64.1 | element 10 |
| 18 | -37.92 | 0.2 | air |  |
| 19 | 21.224 | 5.8 | 1.5168 / 64.1 | element 11 |
| 20 | -21.224 | 1.8 | 1.79631 / 40.9 | element 12 |
| 21 | 45.547 | d21 | air |  |
| 22 | 29.885 | 5 | 1.65844 / 50.8 | element 13 |
| 23 | -29.885 | 0.1 | air |  |
| 24 | 62.246 | 1.8 | 1.79668 / 45.4 | element 14, asphere |
| 25 | 26.783 | 1.8 | air |  |
| 26 | -83.063 | 1.7 | 1.834 / 37.4 | element 15 |
| 27 | 19.258 | 5 | 1.51823 / 58.9 | element 16 |
| 28 | -39.94 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.5685E-05 | -2.039E-08 | 2.6186E-11 | 8.5042E-14 |
| 24 | 0 | -3.4324E-05 | -7.4054E-08 | -3.4715E-10 | 1.0897E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.3381 | mm | 0.157 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.9369 | mm | 0.228 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 116.5 | mm | 0.466 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 76.0792 | mm | 0.304 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005734508_Example01_Tale58.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with these F-numbers. The table prints 2.6 for the
  first one, a misprint: the plots and the other examples have 3.6.
