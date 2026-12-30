# Miniature camera lens, 8 elements, 9.4 mm, f/2.4

- lens: US11947187B2/example-3
- source: US11947187B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.4
- f_number: 2.4
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 8 elements and 16 aspheric surfaces. The focal length is 9.4 mm at f/2.4, with a
half field of 39.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8453 | air | 0 in the patent, stop |
| 2 | 2.6884 | 0.9849 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 9.4405 | 0.05 | air | 2 in the patent, asphere |
| 4 | 10.6125 | 0.33 | 1.68 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 5.0493 | 0.2835 | air | 4 in the patent, asphere |
| 6 | 8.3536 | 0.4179 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 10.4107 | 0.5513 | air | 6 in the patent, asphere |
| 8 | -63.8446 | 0.33 | 1.57 / 37.4 | 7 in the patent, element 4, asphere |
| 9 | -139.8107 | 0.0964 | air | 8 in the patent, asphere |
| 10 | 115.9055 | 0.3968 | 1.68 / 19.2 | 9 in the patent, element 5, asphere |
| 11 | 244.387 | 0.8218 | air | 10 in the patent, asphere |
| 12 | 24.472 | 0.4023 | 1.57 / 37.4 | 11 in the patent, element 6, asphere |
| 13 | 85.6165 | 0.8802 | air | 12 in the patent, asphere |
| 14 | 7.8122 | 0.3828 | 1.55 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 21.6917 | 1.22 | air | 14 in the patent, asphere |
| 16 | -3.9815 | 0.5107 | 1.54 / 55.9 | 15 in the patent, element 8, asphere |
| 17 | 32.6105 | 0.5272 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.52 / 64.2 | 17 in the patent |
| 19 | infinity | 0.9089 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0416 | 0.00073651 | -0.001713 | 0.0025891 | -0.0022713 | 0.0012429 | -0.00042983 | 9.0981e-05 | -1.0731e-05 | 5.3261e-07 |
| 3 | 4.5013 | -0.0087916 | 0.01304 | -0.012483 | 0.0092042 | -0.0048596 | 0.0017987 | -0.00044053 | 6.3052e-05 | -3.9291e-06 |
| 4 | 13.782 | -0.0065026 | 0.013334 | -0.010686 | 0.0064631 | -0.0027864 | 0.00090915 | -0.00022268 | 3.4817e-05 | -2.4159e-06 |
| 5 | 2.7344 | 7.1573e-05 | 0.0078635 | -0.0071085 | 0.0070357 | -0.0048967 | 0.0024282 | -0.00075474 | 0.00012702 | -8.6252e-06 |
| 6 | 17.692 | -0.0092632 | 0.0029582 | -0.00097743 | 0.0027676 | -0.0028434 | 0.0018239 | -0.00065892 | 0.00012208 | -9.1259e-06 |
| 7 | 24.0018 | -0.0092903 | 0.004456 | -0.0048868 | 0.0061993 | -0.0041506 | 0.0017387 | -0.00041587 | 4.8592e-05 | -1.6472e-06 |
| 8 | -99 | -0.011063 | -0.016044 | 0.017065 | -0.016165 | 0.010579 | -0.0045233 | 0.0012388 | -0.00019807 | 1.391e-05 |
| 9 | 25.0769 | -0.013711 | -0.013575 | 0.013988 | -0.013726 | 0.0082447 | -0.002868 | 0.00058063 | -6.4879e-05 | 3.0695e-06 |
| 10 | 9.9946 | -0.027004 | 0.0016651 | 0.0061537 | -0.0093032 | 0.0059099 | -0.0020037 | 0.000372 | -3.5367e-05 | 1.291e-06 |
| 11 | -34.4288 | -0.029621 | 0.0084214 | -0.003673 | 0.0012065 | -0.00038506 | 0.00011929 | -2.8576e-05 | 3.8775e-06 | -2.0532e-07 |
| 12 | -49.077 | -0.028596 | -0.0016152 | 0.0042009 | -0.0027113 | 0.00090719 | -0.00017867 | 2.1022e-05 | -1.4053e-06 | 4.37e-08 |
| 13 | 50 | -0.026883 | -0.0007576 | 0.0035596 | -0.0018136 | 0.0004953 | -7.7786e-05 | 7.0611e-06 | -3.4663e-07 | 7.1609e-09 |
| 14 | 1.4401 | -0.0020093 | -0.013702 | 0.0041393 | -0.0007462 | 8.6252e-05 | -5.9496e-06 | 2.2196e-07 | -3.5584e-09 | 5.8555e-12 |
| 15 | 24.9351 | 0.015008 | -0.016398 | 0.0047241 | -0.00086132 | 0.00010703 | -8.7795e-06 | 4.4821e-07 | -1.2818e-08 | 1.5636e-10 |
| 16 | -1.2265 | -0.0056821 | 0.0007878 | 6.0842e-05 | -1.5401e-05 | 1.2487e-06 | -5.6909e-08 | 1.5666e-09 | -2.4482e-11 | 1.6749e-13 |
| 17 | 22.1426 | -0.01611 | 0.0023932 | -0.00025587 | 1.9682e-05 | -1.1158e-06 | 4.5533e-08 | -1.2423e-09 | 1.9822e-11 | -1.3722e-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.4 | mm | 0.17 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 9.252 mm and the patent prints 9.40. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
