# Wide-angle zoom lens, 14 elements, 20 to 24 mm, f/4.03 to f/4.43

- lens: US7715121B2/embodiment-5
- source: US7715121B2
- example: Fifth Numerical Embodiment, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20 to 24
- f_number: 4.03 to 4.43
- half_field_deg: 56.3 to 51.3
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle zoom lens with a large picture circle by Canon from the patent "Optical system and
optical apparatus including optical system". It has 14 elements in four moving groups.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d13 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 20 | 4.03 | 56.3 | 8.29 | 6.86 | 2.25 | 52.7 |
| 2 | 22 | 4.23 | 53.7 | 5.38 | 5.67 | 2.99 | 56 |
| 3 | 24 | 4.43 | 51.3 | 3.12 | 4.05 | 3.64 | 59.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.6833 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 29.1332 | 6.9 | air |  |
| 3 | 50.8769 | 3.5 | 1.58313 / 59.4 | element 2 |
| 4 | 17.1175 | 8.61 | air | asphere |
| 5 | 72.9282 | 7.7 | 1.65412 / 39.7 | element 3 |
| 6 | -49.4821 | 1.8 | 1.49700 / 81.5 | element 4 |
| 7 | 20.1956 | d7 | air |  |
| 8 | 74.2238 | 3.86 | 1.78472 / 25.7 | element 5 |
| 9 | -521.0662 | 3.82 | air |  |
| 10 | -26.1461 | 1.2 | 1.60311 / 60.6 | element 6 |
| 11 | 2638.6837 | 0.2 | air |  |
| 12 | 29.2148 | 5.74 | 1.56732 / 42.8 | element 7 |
| 13 | -36.5491 | d13 | air |  |
| 14 | infinity | 5.39 | air | stop |
| 15 | -17.2845 | 1 | 1.83481 / 42.7 | element 8 |
| 16 | -31.9588 | 0.2 | air |  |
| 17 | 22.8816 | 3.15 | 1.59270 / 35.3 | element 9 |
| 18 | -57.0853 | 0.2 | air |  |
| 19 | 99.1739 | 1 | 1.83400 / 37.2 | element 10 |
| 20 | 14.536 | 7.2 | 1.49700 / 81.5 | element 11 |
| 21 | -22.5145 | d21 | air |  |
| 22 | -15.4333 | 1.2 | 1.83400 / 37.2 | element 12 |
| 23 | -113.4826 | 0.15 | air |  |
| 24 | 110.4077 | 8.73 | 1.49700 / 81.5 | element 13 |
| 25 | -21.2249 | 0.15 | air |  |
| 26 | -145.8334 | 5 | 1.58313 / 59.4 | element 14 |
| 27 | -36.6383 | d27 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.584245 | -1.2309E-05 | -6.36112E-09 | -4.67542E-12 | -1.93272E-14 |
| 27 | 0 | 1.30782E-05 | 7.28518E-09 | 3.33464E-11 | -4.36057E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20 | mm | 0.08 | printed | lens table of Fifth Numerical Embodiment in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | lens table of Fifth Numerical Embodiment in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Fifth Numerical Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind the stop (surface 14) is printed as 6.86 mm, the same number as the space before
  it at 20 mm. With it the printed total length is missed by 1.47 mm at all three positions and the
  focal lengths by up to 0.7 %. With 5.39 mm all of these agree, so 5.39 mm is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
