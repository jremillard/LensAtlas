# Zoom lens, 8 elements, 36.5992 to 133 mm, f/5.11 to 12

- lens: US6333822B1/example-3
- source: US6333822B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: infinity
- focal_length_mm: 36.5992 to 133
- f_number: 5.11 to 12
- half_field_deg: 29.62 to 9.975
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 36.5992 to 133 mm at f/5.11 to 12, with a half
field of 29.62 to 9.975 degrees. The table gives 7 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 36.5992 | 5.11 | 29.62 | 1.3 | 14.5266 | 10.7513 |
| 2 | 52.6238 | 6.93 | 21.495 | 3.9507 | 9.979 | 22.4198 |
| 3 | 62.7582 | 7.86 | 19.315 | 6.1316 | 8.0891 | 28.8572 |
| 4 | 75.1898 | 8.87 | 15.49 | 8.545 | 6.2863 | 36.2464 |
| 5 | 90.0309 | 9.88 | 13.07 | 11.2893 | 4.5479 | 44.2409 |
| 6 | 107.7978 | 10.92 | 11.005 | 14.0822 | 2.8587 | 53.1373 |
| 7 | 133 | 12 | 9.975 | 17.7807 | 0.8 | 64.0658 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.7165 | 3.4 | 1.497 / 81.61 | element 1 |
| 2 | -31.6639 | 0.8 | 1.8061 / 33.27 | element 2 |
| 3 | -59.8997 | d3 | air |  |
| 4 | -17.9127 | 0.8 | 1.834 / 37.35 | element 3 |
| 5 | 6.1763 | 2.85 | 1.71736 / 29.5 | element 4 |
| 6 | -50.6011 | 1.9 | air |  |
| 7 | infinity | 2.1 | air | stop |
| 8 | 40.3264 | 3 | 1.5145 / 63.05 | element 5, asphere |
| 9 | -7.1815 | 0.8 | 1.80518 / 25.46 | element 6 |
| 10 | -9.4761 | d10 | air |  |
| 11 | 982.0645 | 2.75 | 1.68893 / 31.16 | element 7, asphere |
| 12 | -44.8123 | 4.95 | air | asphere |
| 13 | -10.7517 | 1 | 1.755 / 52.32 | element 8 |
| 14 | -840.6133 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -4.6946 | -5.2623E-05 | -2.0181E-07 | 3.0244E-08 | -7.5987E-11 |
| 11 | 10 | 2.0592E-05 | -2.2486E-07 | -3.8811E-09 | -1.3334E-10 |
| 12 | -1.6255 | -3.9639E-06 | 2.59E-07 | -1.912E-09 | -1.3334E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5992 | mm | 0.146 | printed | Example 3, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.7513 | mm | 0.2195952 | printed | Example 3, in text.md |
| f_2 | focal length | position 2 | 52.6238 | mm | 0.21 | printed | Example 3, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 22.4198 | mm | 0.3157428 | printed | Example 3, in text.md |
| f_3 | focal length | position 3 | 62.7582 | mm | 0.251 | printed | Example 3, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 28.8572 | mm | 0.3765492 | printed | Example 3, in text.md |
| f_4 | focal length | position 4 | 75.1898 | mm | 0.301 | printed | Example 3, in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 36.2464 | mm | 0.4511388 | printed | Example 3, in text.md |
| f_5 | focal length | position 5 | 90.0309 | mm | 0.36 | printed | Example 3, in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 44.2409 | mm | 0.5401854 | printed | Example 3, in text.md |
| f_6 | focal length | position 6 | 107.7978 | mm | 0.431 | printed | Example 3, in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 53.1373 | mm | 0.6467868 | printed | Example 3, in text.md |
| f_7 | focal length | position 7 | 133 | mm | 0.532 | printed | Example 3, in text.md |
| bf_7 | paraxial focus from the last surface | position 7 | 64.0658 | mm | 0.798 | printed | Example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 2 is printed as "-31.6.639". Read as -31.6639 mm: the
  printed focal lengths and image distances come out.
- **Doubtful values:** the aspheric terms of surfaces 8, 11 and 12. As printed the picture on the
  axis is not sharp at the long focal lengths. No single misprint explains it.
- The full angles 38.63 and 19.95 degrees of positions 3 and 7 do not fit the others: they give an
  image height of 22.0 and 23.4 mm instead of about 20.9. 36.63 and 17.95 would fit. The numbers are
  as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
