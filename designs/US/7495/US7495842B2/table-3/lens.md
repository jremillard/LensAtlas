# Zoom projection lens, 13 elements, 15.89 to 30.71 mm, f/2.29 to 3.1

- lens: US7495842B2/table-3
- source: US7495842B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.89 to 30.71
- f_number: 2.29 to 3.1
- half_field_deg: 32.99 to 18.215
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Casio for a projector with a micromirror display (DMD). The rows run from
the screen side to the display. It has 13 elements and 2 aspheric surfaces. The focal length is
15.89 to 30.71 mm at f/2.29 to 3.1. The last two surfaces are the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1700 from surface 1.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | d2 | d11 | d23 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 15.89 | 2.29 | 32.99 | 1.05 | 24.74 | 34.7 | 0.4932824 |
| 2 | 23.86 | 2.68 | 22.955 | 5.13 | 8.95 | 46.4 | 0.4991925 |
| 3 | 30.71 | 3.1 | 18.215 | 1.63 | 1.07 | 57.79 | 0.4881572 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.06 | 2.5 | 1.5168 / 64.2 | element 1 |
| 2 | -347.731 | d2 | air |  |
| 3 | 72.595 | 2 | 1.8061 / 40.73 | element 2, asphere |
| 4 | 14.002 | 5.4 | air |  |
| 5 | -59.301 | 2.2 | 1.7725 / 49.65 | element 3 |
| 6 | 27.37 | 5.14 | 1.71736 / 29.5 | element 4 |
| 7 | -42.288 | 3.37 | air |  |
| 8 | -14.769 | 5.02 | 1.8042 / 46.49 | element 5 |
| 9 | -34.236 | 0.2 | air |  |
| 10 | 430.013 | 2.81 | 1.72342 / 37.99 | element 6 |
| 11 | -54.157 | d11 | air |  |
| 12 | 26.18 | 6.02 | 1.497 / 81.61 | element 7 |
| 13 | -102.97 | 0.49 | air |  |
| 14 | 38.129 | 3.15 | 1.497 / 81.61 | element 8 |
| 15 | 175.97 | 5.59 | air |  |
| 16 | -32.924 | 1.01 | 1.8042 / 46.49 | element 9 |
| 17 | 22.036 | 4.75 | 1.58313 / 59.46 | element 10 |
| 18 | -116.732 | 0.63 | air | asphere |
| 19 | 37.434 | 6.19 | 1.58913 / 61.25 | element 11 |
| 20 | -27.472 | 0.2 | air |  |
| 21 | -126.349 | 1.2 | 1.8042 / 46.49 | element 12 |
| 22 | 19.999 | 7.97 | 1.48749 / 70.45 | element 13 |
| 23 | -31.455 | d23 | air |  |
| 24 | infinity | 3 | 1.48745 / 64.84 | cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -40.523 | 4.15298E-05 | -1.11255E-07 | 5.9425E-10 | -1.91685E-12 | 3.39854E-15 |
| 18 | -23.3484 | 2.7898E-05 | 1.99246E-08 | -6.61347E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.89 | mm | 0.0636 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 23.86 | mm | 0.0954 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 30.71 | mm | 0.123 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is where the chief rays cross the axis at the wide end when the light falls on the
  display as the lens needs it for a sharp picture.
- The rows are numbered in order. The patent also prints group numbers such as 101.
- Focal lengths are printed for 550 nm, indices for the d line; the difference is usually below 0.1
  %.
- The table was read by an AI from the text of the patent and traced before it was taken.
