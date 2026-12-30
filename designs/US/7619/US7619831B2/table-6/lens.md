# Zoom projection lens, 11 elements, 15.91 to 30.75 mm, f/2.29 to 3.31

- lens: US7619831B2/table-6
- source: US7619831B2
- example: Table 6 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.91 to 30.75
- f_number: 2.29 to 3.31
- half_field_deg: 32.985 to 18.195
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 11 elements and 2 aspheric surfaces. The focal length is
15.91 to 30.75 mm at f/2.29 to 3.31. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d9 | d19 | d21 |
|---|---|---|---|---|---|---|
| 1 | 15.91 | 2.29 | 32.985 | 21.52 | 34 | 0.4966043 |
| 2 | 23.87 | 2.83 | 23.09 | 7.37 | 46.61 | 0.4744419 |
| 3 | 30.75 | 3.31 | 18.195 | 1.03 | 57.57 | 0.4680358 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.609 | 2 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 13.936 | 7.16 | air |  |
| 3 | -55.261 | 4.47 | 1.8042 / 46.49 | element 2 |
| 4 | 62.939 | 3.54 | 1.71736 / 29.5 | element 3 |
| 5 | -42.793 | 3.49 | air |  |
| 6 | -14.809 | 1.4 | 1.7725 / 49.65 | element 4 |
| 7 | -32.264 | 0.2 | air |  |
| 8 | -4189.768 | 2.81 | 1.8061 / 33.27 | element 5 |
| 9 | -46.197 | d9 | air |  |
| 10 | 25.051 | 5.26 | 1.60311 / 60.74 | element 6 |
| 11 | -81.366 | 6.45 | air |  |
| 12 | -32.301 | 1 | 1.7859 / 43.93 | element 7 |
| 13 | 20.9 | 4.52 | 1.66955 / 55.4 | element 8 |
| 14 | -95.786 | 0.2 | air | asphere |
| 15 | 35.518 | 8.74 | 1.497 / 81.61 | element 9 |
| 16 | -24.11 | 0.5 | air |  |
| 17 | -257.077 | 2.22 | 1.8042 / 46.49 | element 10 |
| 18 | 19.857 | 7.77 | 1.48749 / 70.45 | element 11 |
| 19 | -33.461 | d19 | air |  |
| 20 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -17.153 | 4.5589E-05 | -7.8931E-08 | 4.348E-10 | -1.1593E-12 | 2.206E-15 |
| 14 | -111.48 | 1.7176E-05 | 1.009E-07 | -1.4778E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.91 | mm | 0.0636 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 23.87 | mm | 0.0955 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 30.75 | mm | 0.123 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Row 14 (surface 223): the patent prints A6 = -1.0090E-07. The sister tables have a positive term,
  and only the positive sign gives a sharp image, so the minus sign is a misprint.
- Surface 10 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 111.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
