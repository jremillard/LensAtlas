# Zoom projection lens, 11 elements, 16.13 to 19.35 mm, f/1.58 to 1.68

- lens: US7706079B2/example-2
- source: US7706079B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 16.13 to 19.35
- f_number: 1.58 to 1.68
- half_field_deg: 37 to 31.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 3 aspheric surfaces. The focal length is 16.13 to 19.35 mm at f/1.58 to 1.68,
with a half field of 37 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d12 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.13 | 1.58 | 37 | 10.02 | 9.45 | 17.63 | 0.59 | -0.1893397 |
| 2 | 19.35 | 1.68 | 31.6 | 8.2 | 0.69 | 21.75 | 7.05 | -0.2761615 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.786 | 1.8 | 1.8061 / 33.3 | element 1 |
| 2 | 21.683 | 0.08 | 1.52771 / 41.8 | thin plastic layer |
| 3 | 18.725 | 11.4 | air | asphere |
| 4 | -88.158 | 1.6 | 1.60311 / 60.6 | element 2 |
| 5 | 44.638 | d5 | air |  |
| 6 | infinity | 2.83 | 1.84666 / 23.8 | element 3 |
| 7 | -98.895 | 0.2 | air |  |
| 8 | 41.998 | 3.59 | 1.8061 / 33.3 | element 4 |
| 9 | 122.121 | d9 | air |  |
| 10 | 51.05 | 5.03 | 1.7725 / 49.6 | element 5 |
| 11 | -67.926 | 1.3 | 1.84666 / 23.8 | element 6 |
| 12 | -174.168 | d12 | air |  |
| 13 | -35.017 | 1.5 | 1.80348 / 40.4 | element 7, asphere |
| 14 | -93.057 | 3.4 | air | asphere |
| 15 | -19.601 | 1.2 | 1.84666 / 23.8 | element 8 |
| 16 | 76.886 | 5.43 | 1.60311 / 60.6 | element 9 |
| 17 | -27.009 | 0.2 | air |  |
| 18 | -345.777 | 7.42 | 1.6516 / 58.4 | element 10 |
| 19 | -21.821 | d19 | air |  |
| 20 | 58.875 | 5.76 | 1.713 / 53.9 | element 11 |
| 21 | -93.946 | 7.4 | air |  |
| 22 | infinity | 29.5 | 1.5168 / 64.2 | glass block or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 9.2611113E-05 | -3.2210461E-05 | 1.7526437E-06 | -8.0129966E-08 | -3.075548E-09 | 1.0051556E-10 | 1.0080899E-11 | 9.7871354E-14 | -3.733497E-14 | -2.9733503E-15 | -4.9902734E-17 | 1.1190428E-17 | 1.0479534E-18 | -6.3763788E-20 |
| 13 | 0 | -5.5767565E-06 | 2.0242095E-04 | -4.2191169E-06 | -8.9223906E-07 | -5.4145676E-08 | 1.3351071E-10 | 1.9573862E-10 | 3.9334383E-11 | 3.5010492E-12 | 3.5504609E-14 | -3.5949533E-14 | -6.3466711E-15 | -3.9797372E-16 | 9.2241979E-17 |
| 14 | 0 | 0 | 2.1988147E-04 | 0 | -1.2949358E-06 | -2.8892279E-08 | 1.8084925E-09 | 2.6348658E-10 | 1.4594705E-11 | 8.0948966E-14 | -1.2338114E-13 | -1.2909348E-14 | -6.0826481E-16 | 4.2713276E-17 | 1.3409493E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.13 | mm | 0.0645 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 19.35 | mm | 0.0774 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints a back focus of 26.82 mm at the wide end, in air. It agrees with an object about
  1.4 m away; at that distance the image is at the last surface.
- K is 0 for a sphere, as in the usual formula.
- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
