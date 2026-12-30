# Zoom projection lens, 11 elements, 15.91 to 30.74 mm, f/2.29 to 3.32

- lens: US7619831B2/table-5
- source: US7619831B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.74
- f_number: 2.29 to 3.32
- half_field_deg: 32.955 to 18.185
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 11 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.74 mm at f/2.29 to 3.32. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d9 | d20 | d22 |
|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 32.955 | 21.27 | 34 | 0.4992923 |
| 2 | 23.87 | 2.84 | 23.065 | 7.28 | 46.57 | 0.4846322 |
| 3 | 30.74 | 3.32 | 18.185 | 1.03 | 57.47 | 0.4747714 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.818 | 2 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 13.821 | 5.07 | air |  |
| 3 | -61.576 | 1.8 | 1.72916 / 54.66 | element 2 |
| 4 | 33.133 | 6.44 | 1.64769 / 33.84 | element 3 |
| 5 | -40.852 | 4.76 | air |  |
| 6 | -14.816 | 2 | 1.8042 / 46.49 | element 4 |
| 7 | -30.485 | 0.2 | air |  |
| 8 | 446.03 | 3.03 | 1.72825 / 28.31 | element 5 |
| 9 | -51.607 | d9 | air |  |
| 10 | 23.959 | 5.26 | 1.497 / 81.61 | element 6 |
| 11 | -110.028 | 0.2 | air |  |
| 12 | 69.238 | 3.4 | 1.48749 / 70.45 | element 7 |
| 13 | 293.035 | 6.47 | air |  |
| 14 | -25.161 | 4 | 1.80139 / 45.45 | element 8 |
| 15 | -101.098 | 0.2 | air | asphere |
| 16 | 39.067 | 6.95 | 1.497 / 81.61 | element 9 |
| 17 | -21.172 | 0.2 | air |  |
| 18 | 427.2 | 1.2 | 1.7859 / 43.93 | element 10 |
| 19 | 17.972 | 7.56 | 1.48749 / 70.45 | element 11 |
| 20 | -47.501 | d20 | air |  |
| 21 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -13.955 | 4.4147E-05 | -7.1947E-08 | 4.2256E-10 | -1.1748E-12 | 2.2963E-15 |
| 15 | -106.1 | 1.9459E-05 | 8.2785E-08 | -1.0865E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 23.87 | mm | 0.0955 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 30.74 | mm | 0.123 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table names the space behind surface 9 "D8" but lists its values as D9. They fit: focal length
  and image distance agree at all positions.
- d20 at the wide end is printed as 24.00. With that the image would lie 10 mm farther back. 34.00
  puts it in the same place as at the other positions, and the sister tables also have 34.00.
- Surface 13 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
