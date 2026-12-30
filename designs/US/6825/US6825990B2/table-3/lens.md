# Zoom lens, 25 elements, 1 to 20 mm

- lens: US6825990B2/table-3
- source: US6825990B2
- example: Table 3 in text.md
- type: zoom lens
- elements: 25
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 1 to 20
- half_field_deg: 33.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
25 elements and 1 aspheric surface. The focal length is 1 to 20 mm, with a half field of 33.85
degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | half field (deg) | d11 | d20 | d23 | d44 |
|---|---|---|---|---|---|---|
| 1 | 1 | 33.85 | 0.08 | 6.74 | 0.54 | 0.9065592 |
| 2 | 2.11 | not given | 2.85 | 3.57 | 0.93 | 0.917844 |
| 3 | 4.06 | not given | 4.47 | 1.69 | 1.19 | 0.9171417 |
| 4 | 13.33 | not given | 6.16 | 0.43 | 0.76 | 0.9245977 |
| 5 | 20 | not given | 6.47 | 0.73 | 0.16 | 0.8947535 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.1125 | 0.21951 | 1.75453 | element 1 |
| 2 | 28.326 | 0.80928 | air |  |
| 3 | 56.8148 | 0.21951 | 1.81264 | element 2 |
| 4 | 14.9249 | 1.69238 | 1.6052 | element 3 |
| 5 | -19.2336 | 0.91378 | air |  |
| 6 | 14.8215 | 0.91117 | 1.49845 | element 4 |
| 7 | 599.6105 | 0.01829 | air |  |
| 8 | 12.8169 | 0.77823 | 1.6052 | element 5 |
| 9 | 58.8537 | 0.01829 | air |  |
| 10 | 8.478 | 0.71456 | 1.73234 | element 6 |
| 11 | 19.3234 | d11 | air |  |
| 12 | 27.8681 | 0.08537 | 1.88815 | element 7, asphere |
| 13 | 1.9627 | 0.72265 | air |  |
| 14 | -15.0271 | 0.80385 | 1.81264 | element 8 |
| 15 | -1.845 | 0.08537 | 1.75844 | element 9 |
| 16 | 3.743 | 0.08325 | air |  |
| 17 | 2.8552 | 0.6843 | 1.60718 | element 10 |
| 18 | -4.8336 | 0.1069 | air |  |
| 19 | -3.0309 | 0.08537 | 1.83945 | element 11 |
| 20 | -16.4257 | d20 | air |  |
| 21 | -3.4527 | 0.08537 | 1.74678 | element 12 |
| 22 | 5.7 | 0.34146 | 1.85504 | element 13 |
| 23 | -321.3362 | d23 | air |  |
| 24 | infinity | 0.15854 | air | stop |
| 25 | 43.9054 | 0.53392 | 1.66152 | element 14 |
| 26 | -4.255 | 0.01829 | air |  |
| 27 | 11.3523 | 0.26799 | 1.51825 | element 15 |
| 28 | -454.6526 | 0.01829 | air |  |
| 29 | 10.9151 | 0.73123 | 1.51825 | element 16 |
| 30 | -3.9122 | 0.21951 | 1.83932 | element 17 |
| 31 | -25.7207 | 4.29268 | air |  |
| 32 | 6.1897 | 0.71707 | 1.51825 | element 18 |
| 33 | -6.5219 | 0.2032 | air |  |
| 34 | -9.4702 | 0.21951 | 1.83945 | element 19 |
| 35 | 3.5244 | 0.76257 | 1.51977 | element 20 |
| 36 | -10.7857 | 0.50836 | air |  |
| 37 | 10.5784 | 0.84487 | 1.48915 | element 21 |
| 38 | -3.72 | 0.21951 | 1.83932 | element 22 |
| 39 | -17.4607 | 0.02156 | air |  |
| 40 | 6.3961 | 0.59703 | 1.52033 | element 23 |
| 41 | -8.6239 | 0.54878 | air |  |
| 42 | infinity | 3.65854 | 1.60718 | element 24 |
| 43 | infinity | 1.97561 | 1.51825 | element 25 |
| 44 | infinity | d44 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 8.589 | -3.026E-05 | 3.889E-03 | 7.506E-05 | -6.685E-04 | -2.698E-04 | 1.869E-04 | 4.075E-04 | -1.344E-04 | -1.61E-04 | 6.539E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 2.11 | mm | 0.00844 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 4.06 | mm | 0.0162 | printed | Table 3 in text.md |
| f_4 | focal length | position 4 | 13.33 | mm | 0.0533 | printed | Table 3 in text.md |
| f_5 | focal length | position 5 | 20 | mm | 0.08 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths with the shortest focal length as unit; they are entered as mm.
- The patent also has odd aspheric terms: A' to E' are taken as those of h³, h⁵, h⁷, h⁹ and h¹¹, B
  to F as those of h⁴ to h¹². Its formula is only a picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
