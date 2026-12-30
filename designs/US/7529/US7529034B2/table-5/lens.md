# Zoom projection lens, 16 elements, 15.94 to 30.85 mm, f/2.29 to 3.3

- lens: US7529034B2/table-5
- source: US7529034B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.94 to 30.85
- f_number: 2.29 to 3.3
- half_field_deg: 33 to 18.385
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 16 elements and 1 aspheric surface. The focal length is 15.94
to 30.85 mm at f/2.29 to 3.3. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d9 | d13 | d27 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 15.94 | 2.29 | 33 | 2.73 | 28.38 | 34 | 0.4772723 |
| 2 | 22.19 | 2.68 | 24.865 | 2.73 | 12.29 | 44.11 | 0.4791842 |
| 3 | 30.85 | 3.3 | 18.385 | 2.73 | 0.79 | 58.13 | 0.4658495 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.171 | 2 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 13.341 | 8.42 | air |  |
| 3 | -23.394 | 1 | 1.835 / 42.98 | element 2 |
| 4 | 160.32 | 4.05 | 1.68893 / 31.16 | element 3 |
| 5 | -17.249 | 0.99 | air |  |
| 6 | -13.375 | 1.4 | 1.834 / 37.35 | element 4 |
| 7 | -32.894 | 0.2 | air |  |
| 8 | -1418.468 | 2.58 | 1.68893 / 31.16 | element 5 |
| 9 | -36.354 | d9 | air |  |
| 10 | -20.207 | 1.4 | 1.71736 / 29.5 | element 6 |
| 11 | -24.219 | 0.2 | air |  |
| 12 | -208.066 | 1.86 | 1.72342 / 37.99 | element 7 |
| 13 | -62.448 | d13 | air |  |
| 14 | 344.533 | 3.61 | 1.5924 / 68.3 | element 8 |
| 15 | -41.839 | 0.2 | air |  |
| 16 | 31.495 | 5.76 | 1.497 / 81.61 | element 9 |
| 17 | -34.743 | 1.4 | 1.72 / 50.35 | element 10 |
| 18 | -120.584 | 2.53 | air |  |
| 19 | -39.047 | 1.4 | 1.6968 / 55.48 | element 11 |
| 20 | -126.866 | 11.55 | air |  |
| 21 | -146.352 | 2.87 | 1.62004 / 36.3 | element 12 |
| 22 | -33.336 | 0.2 | air |  |
| 23 | 121.732 | 1.4 | 2.0816 / 30.38 | element 13 |
| 24 | 20.14 | 5.5 | 1.48749 / 70.45 | element 14 |
| 25 | -78.168 | 0.2 | air |  |
| 26 | 67.351 | 2.26 | 1.834 / 37.35 | element 15 |
| 27 | -2544.352 | d27 | air |  |
| 28 | -100 | 3 | 1.7433 / 49.23 | element 16 |
| 29 | -44 | 0.66 | air |  |
| 30 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -3.59128 | 4.35781E-05 | -8.78977E-08 | 1.32926E-09 | -8.46794E-12 | 2.87098E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.94 | mm | 0.0638 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 22.19 | mm | 0.0888 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 30.85 | mm | 0.123 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 17 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
