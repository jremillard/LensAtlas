# Infrared lens, 2 elements, 1.39 mm, f/2

- lens: US12411312B2/embodiment-10
- source: US12411312B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: infrared lens
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.39
- f_number: 2
- half_field_deg: 26.8
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system and time of
flight sensing module". It has 2 elements and 4 aspheric surfaces. The focal length is 1.39 mm at
f/2, with a half field of 26.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.138 | air | stop |
| 2 | 0.4622 | 0.527 | 1.581 / 30.055 | element 1, asphere |
| 3 | 0.8817 | 0.107 | air | asphere |
| 4 | infinity | 0.105 | air |  |
| 5 | -1.123 | 0.461 | 1.655 / 18.4 | element 2, asphere |
| 6 | -1.8577 | 0.301 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.25654 | 1.37546E+00 | 6.48977E+00 | -1.14033E+02 | 2.00792E+03 | -1.828E+04 | 8.93033E+04 | -1.7384E+05 |
| 3 | -19.2059 | 4.93535E+00 | 2.32361E+01 | -2.74311E+03 | 1.08056E+05 | -1.98174E+06 | 1.78199E+07 | -5.56941E+07 |
| 5 | -31.8249 | -5.99261E+00 | -3.51464E+01 | 2.35681E+03 | -8.14647E+04 | 1.29913E+06 | -1.03223E+07 | 2.86263E+07 |
| 6 | -3.15162 | -8.49383E-01 | -3.15199E+00 | -2.23302E+01 | 3.73038E+02 | -2.35241E+03 | 6.8443E+03 | -8.02406E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.39 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.77 | mm | 0.0462 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
