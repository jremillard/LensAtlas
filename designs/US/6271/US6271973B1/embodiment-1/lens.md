# Zoom lens, 7 elements, 39.9011 to 129.0071 mm, f/5.23 to 12

- lens: US6271973B1/embodiment-1
- source: US6271973B1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.9011 to 129.0071
- f_number: 5.23 to 12
- half_field_deg: 27.63 to 9.285
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 39.9011 to 129.0071 mm at f/5.23 to 12, with a
half field of 27.63 to 9.285 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.9011 | 5.23 | 27.63 | 1.3 | 15.4437 | 10.4618 |
| 2 | 74.1201 | 8.63 | 15.735 | 5.5244 | 7.2327 | 34.2273 |
| 3 | 89.987 | 9.84 | 13.13 | 7.5843 | 5.0473 | 43.9949 |
| 4 | 129.0071 | 12 | 9.285 | 12.2785 | 1 | 65.3252 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.4241 | 3.2 | 1.497 / 81.61 | element 1 |
| 2 | -41.4416 | 0.8 | 1.69895 / 30.05 | element 2 |
| 3 | -90.8209 | d3 | air |  |
| 4 | -16.1776 | 0.8 | 1.83481 / 42.72 | element 3 |
| 5 | 37.1694 | 3 | 1.59551 / 39.23 | element 4 |
| 6 | -30.1045 | 3.25 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 35.0282 | 2.1 | 1.5145 / 63.05 | element 5, asphere |
| 9 | -16.2556 | d9 | air | asphere |
| 10 | -202.7946 | 2.4 | 1.68893 / 31.16 | element 6, asphere |
| 11 | -33.8494 | 3.85 | air | asphere |
| 12 | -11.4234 | 1 | 1.804 / 46.58 | element 7 |
| 13 | -187.8519 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 5.6429 | 4.3684E-05 | 3.8891E-06 | -1.4583E-07 | 5.0827E-09 |
| 9 | -2.2589 | 3.5316E-05 | 4.7201E-06 | -1.9727E-07 | 6.3548E-09 |
| 10 | -10 | 3.2681E-05 | 1.1056E-06 | -1.9727E-08 | 1.2038E-10 |
| 11 | -0.3404 | -2.8972E-05 | 1.24E-06 | -2.5194E-08 | 9.8036E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9011 | mm | 0.16 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.4618 | mm | 0.2394066 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 74.1201 | mm | 0.296 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 34.2273 | mm | 0.4447206 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 89.987 | mm | 0.36 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 43.9949 | mm | 0.539922 | printed | Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 129.0071 | mm | 0.516 | printed | Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 65.3252 | mm | 0.7740426 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints -90.9209 for radius 3. With -90.8209 the first group has its printed
  focal length 46.5838, and the four focal lengths and image distances come out as printed; as
  printed they are up to 0.2 % off.
- Misprint: four exponents of surfaces 10 and 11. The table prints C_8 = -1.9727 x 10^-7 and C_10 =
  1.2038 x 10^-9 for surface 10, C_8 = -2.5194 x 10^-7 and C_10 = 9.8036 x 10^-9 for surface 11.
  Used here: 10^-8, 10^-10, 10^-8 and 10^-11, as in the very similar example 4. The picture then is
  sharp at all four positions; as printed the rays at the edge are lost. The mantissas are as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
