# Zoom lens, 5 elements, 25.75 to 72.82 mm, f/5.8 to 7.9

- lens: US5999330A/embodiment
- source: US5999330A
- example: Tables 1A to 1C in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 25.75 to 72.82
- f_number: 5.8 to 7.9
- half_field_deg: 33 to 13
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Zoom lens". It has 5 elements and 3 aspheric
surfaces. The focal length is 25.75 to 72.82 mm at f/5.8 to 7.9, with a half field of 33 to 13
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is N_e, at the e line (546.1 nm). The Abbe number is printed as v.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d9 | d11 | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 25.75 | 5.8 | 2.551 | 8.49 | 5.94 | 33 |
| 2 | 33.39 | 6.55 | 5.042 | 5.999 | 11.54 | not given |
| 3 | 43.3 | 7.14 | 7.12 | 3.921 | 18.69 | 22 |
| 4 | 56.15 | 7.79 | 8.838 | 2.203 | 27.87 | not given |
| 5 | 72.82 | 7.9 | 10.247 | 0.794 | 39.67 | 13 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.555 | 2.325 | 1.604 / 43.56 | element 1, asphere |
| 2 | 100.981 | 0.5 | air |  |
| 3 | -125.137 | 1 | 1.792 / 25.67 | element 2 |
| 4 | 24.2399 | 2.72 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -6.7132 | 0.941 | 1.503 / 56.4 | element 3 |
| 7 | -9.6687 | 0.2 | air |  |
| 8 | 23.5706 | 4.337 | 1.502 / 56.28 | element 4 |
| 9 | -10.1059 | d9 | air | asphere |
| 10 | -10.2561 | 1.7 | 1.586 / 60.72 | element 5, asphere |
| 11 | 150.74 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.4330002 | -3.3955E-05 | -8.0185E-07 | 2.6477E-08 | 1.5907E-09 | -1.8228E-10 | 4.411E-12 | 1.2874E-14 | -1.0756E-15 |
| 9 | -0.8711596 | 1.1431E-04 | 3.5324E-07 | 1.4379E-07 | -8.9718E-09 | 1.0087E-10 | 5.2467E-12 | -1.6569E-13 | 1.3787E-15 |
| 10 | -0.632922 | 1.2608E-04 | 1.5966E-06 | -5.0007E-08 | 7.3404E-10 | -1.117E-11 | 5.3055E-14 | 1.2317E-15 | -1.3001E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.75 | mm | 0.103 | printed | Tables 1A to 1C in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.94 | mm | 0.05 | printed | Tables 1A to 1C in text.md |
| f_2 | focal length | position 2 | 33.39 | mm | 0.134 | printed | Tables 1A to 1C in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 11.54 | mm | 0.05 | printed | Tables 1A to 1C in text.md |
| f_3 | focal length | position 3 | 43.3 | mm | 0.173 | printed | Tables 1A to 1C in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 18.69 | mm | 0.05 | printed | Tables 1A to 1C in text.md |
| f_4 | focal length | position 4 | 56.15 | mm | 0.225 | printed | Tables 1A to 1C in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 27.87 | mm | 0.05 | printed | Tables 1A to 1C in text.md |
| f_5 | focal length | position 5 | 72.82 | mm | 0.291 | printed | Tables 1A to 1C in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 39.67 | mm | 0.05 | printed | Tables 1A to 1C in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half fields of 33, 22 and 13 degrees are printed in the description of the plots, for the
  wide, the middle and the long setting. The middle one is taken as position 3: only there it gives
  nearly the same picture height as the ends.
- The powers of ten of the aspheric terms are printed as e^-4 and so on.
- Stop diameters at the five positions: 3.65, 4.2, 5.00, 5.97 and 7.71 mm.
- The focal lengths from the table are 25.77, 33.41, 43.33, 56.18 and 72.83 mm, about 0.02 mm above
  the printed ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
