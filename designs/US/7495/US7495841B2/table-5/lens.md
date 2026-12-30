# Zoom projection lens, 16 elements, 15.87 to 30.6 mm, f/2.29 to 3.31

- lens: US7495841B2/table-5
- source: US7495841B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.87 to 30.6
- f_number: 2.29 to 3.31
- half_field_deg: 33.07 to 18.255
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 16 elements and 1 aspheric surface. The focal length is 15.87
to 30.6 mm at f/2.29 to 3.31. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d15 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.87 | 2.29 | 33.07 | 1.33 | 7.13 | 23.05 | 34.01 | 0.4746959 |
| 2 | 22.08 | 2.69 | 24.655 | 6.65 | 4.87 | 11 | 42.97 | 0.479819 |
| 3 | 30.6 | 3.31 | 18.255 | 4.35 | 3.52 | 0.8 | 56.82 | 0.4871182 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.022 | 2.2 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 83.614 | 2 | 1.80139 / 45.45 | element 2, asphere |
| 4 | 15.804 | 5.46 | air |  |
| 5 | -27.998 | 1 | 2.0816 / 30.38 | element 3 |
| 6 | 23.484 | 6.48 | 1.71736 / 29.5 | element 4 |
| 7 | -16.251 | 0.8 | air |  |
| 8 | -14.365 | 1.4 | 1.8042 / 46.49 | element 5 |
| 9 | -42.434 | 0.21 | air |  |
| 10 | 155.641 | 3.05 | 1.7495 / 35.04 | element 6 |
| 11 | -37.776 | d11 | air |  |
| 12 | -16.628 | 1.4 | 1.497 / 81.61 | element 7 |
| 13 | -25.613 | 0.21 | air |  |
| 14 | infinity | 2.14 | 1.54814 / 45.82 | element 8 |
| 15 | -64.394 | d15 | air |  |
| 16 | infinity | 3.74 | 1.5924 / 68.3 | element 9 |
| 17 | -35.189 | 0.2 | air |  |
| 18 | 34.041 | 6.18 | 1.497 / 81.61 | element 10 |
| 19 | -26.245 | 1.52 | 1.7859 / 43.93 | element 11 |
| 20 | -103.019 | 3.53 | air |  |
| 21 | -35.875 | 1.4 | 1.8042 / 46.49 | element 12 |
| 22 | -77.151 | 7.78 | air |  |
| 23 | -86.757 | 2.63 | 1.68893 / 31.16 | element 13 |
| 24 | -30.234 | 4.02 | air |  |
| 25 | 89.629 | 2.5 | 2.0816 / 30.38 | element 14 |
| 26 | 20.319 | 5.04 | 1.497 / 81.61 | element 15 |
| 27 | -79.817 | 0.25 | air |  |
| 28 | 63.771 | 2.35 | 1.72342 / 37.99 | element 16 |
| 29 | infinity | d29 | air |  |
| 30 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -8.94776 | 3.82802E-05 | -9.05276E-08 | 1.04961E-09 | -5.94446E-12 | 1.94986E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.87 | mm | 0.0635 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 22.08 | mm | 0.0883 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 30.6 | mm | 0.122 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The middle focal length is printed as 20.08 mm. The table gives 22.08 mm, and the printed field
  (49.31 degrees) agrees with that, so 22.08 is used.
- Surface 16 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
