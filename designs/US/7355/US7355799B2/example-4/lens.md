# Projection lens, 13 elements, focal length 1, f/2.5

- lens: US7355799B2/example-4
- source: US7355799B2
- example: Table 10 in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 13 elements and 4 aspheric surfaces. The focal length is 1 at f/2.5, with a half field of 43.5
degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 81.3616 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8689 | 1.491 / 57.6 | element 1, asphere |
| 2 | 11.6976 | 1.1922 | air | asphere |
| 3 | 6.5386 | 0.2998 | 1.80517 / 25.4 | element 2 |
| 4 | 2.9741 | 2.0399 | air |  |
| 5 | -58.2045 | 0.2498 | 1.7725 / 49.6 | element 3 |
| 6 | 2.6208 | 1.5989 | 1.62588 / 35.7 | element 4 |
| 7 | -3.1504 | 0.2498 | 1.804 / 46.6 | element 5 |
| 8 | 9.0778 | 6.9389 | air |  |
| 9 | infinity | 1.1867 | air |  |
| 10 | infinity | 1.0501 | air | stop |
| 11 | 3.3158 | 0.4803 | 1.84665 / 23.8 | element 6 |
| 12 | 21.3133 | 0.9708 | air |  |
| 13 | -6.0931 | 0.1624 | 1.804 / 46.6 | element 7 |
| 14 | 2.3791 | 1.1644 | 1.497 / 81.6 | element 8 |
| 15 | -2.8852 | 0.025 | air |  |
| 16 | -4.5561 | 0.3741 | 1.491 / 57.6 | element 9, asphere |
| 17 | -12.165 | 0.025 | air | asphere |
| 18 | 8.1243 | 1.0703 | 1.497 / 81.6 | element 10 |
| 19 | -1.9828 | 0.1686 | 1.834 / 37.2 | element 11 |
| 20 | 4.0303 | 0.9981 | 1.48749 / 70.2 | element 12 |
| 21 | -4.5083 | 0.0626 | air |  |
| 22 | 10.0221 | 1.2083 | 1.497 / 81.6 | element 13 |
| 23 | -3.2706 | 3.2826 | air |  |
| 24 | infinity | 1.499 | 1.835 / 43 | glass block or cover glass |
| 25 | infinity | 3.5351 | 1.5168 / 64.2 | glass block or cover glass |
| 26 | infinity | 0.002882385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -148.9081 | 2.5756E-04 | 7.6571E-03 | -1.7172E-03 | -2.1524E-04 | 1.4632E-04 | -1.7353E-05 | -1.5775E-06 | 5.2827E-07 | -3.5084E-08 |
| 2 | -1.2324 | 5.7968E-04 | 6.9281E-03 | -2.2845E-03 | 5.2799E-05 | 4.3642E-05 | -3.6897E-06 | 8.9261E-07 | -2.489E-07 | 1.5527E-08 |
| 16 | 0 | 0 | 1.3376E-02 | 0 | -1.8188E-04 | 0 | 7.8196E-05 | 0 | 1.9514E-04 | 0 |
| 17 | 0 | 0 | 1.5008E-02 | 0 | -3.4795E-04 | 0 | -1.8341E-05 | 0 | 1.2016E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- Surface 9 is a mask.
- The table was read by an AI from the text of the patent and traced before it was taken.
