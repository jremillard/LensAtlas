# Projection zoom lens with an image inside, 23 elements, 5.68 to 6.24 mm, f/1.99

- lens: US10288858B2/example-1
- source: US10288858B2
- example: Example 1, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.68 to 6.24
- f_number: 1.99
- half_field_deg: 68.5 to 66.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens having a first
optical system formed on a magnification side, and a second optical system formed on the reduction
side, with an intermediate image formed therebetween, projection display device, and imaging
apparatus using the same". It has 23 elements with 6 aspheric surfaces. The focal length is 5.68 to
6.24 mm at f/1.99, with a half field of 68.5 to 66.6 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 32. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d16 | d22 | d24 | d44 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.68 | 1.99 | 68.5 | 3.52 | 51.36 | 10.45 | 1.56 | 1.623258 |
| 2 | 6.24 | 1.99 | 66.6 | 0.64 | 48.26 | 14.03 | 3.96 | 1.603888 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.7545 | 4.6577 | 1.491 / 57.58 | asphere |
| 2 | 8774.2423 | 6.4431 | air | asphere |
| 3 | 82.8514 | 2.9003 | 1.6516 / 58.55 |  |
| 4 | 31.5052 | 10.7528 | air |  |
| 5 | 91.3359 | 2.1004 | 1.883 / 40.80 |  |
| 6 | 21.794 | 11.5382 | air |  |
| 7 | -2270.2574 | 1.6006 | 1.55032 / 75.50 |  |
| 8 | 93.7153 | 3.5427 | air |  |
| 9 | 37.9561 | 5.76 | 1.497 / 81.54 | asphere |
| 10 | 35.4716 | 3.9433 | air | asphere |
| 11 | -316.1448 | 7.8804 | 1.84666 / 23.78 |  |
| 12 | -283.697 | d12 | air |  |
| 13 | 165.7776 | 5.0217 | 1.6516 / 58.55 |  |
| 14 | -80.7911 | 0.4005 | air |  |
| 15 | 143.2131 | 3.0002 | 1.55032 / 75.50 |  |
| 16 | -246.8528 | d16 | air |  |
| 17 | 85.4495 | 10.3523 | 1.6516 / 58.55 |  |
| 18 | -60.8542 | 0.2838 | air |  |
| 19 | 81.8067 | 14.9412 | 1.61997 / 63.88 |  |
| 20 | -33.7235 | 2.919 | 1.76182 / 26.52 |  |
| 21 | 35.1867 | 11.2572 | 1.497 / 81.54 |  |
| 22 | 1139.3782 | d22 | air |  |
| 23 | -53.9733 | 4.5537 | 1.84666 / 23.78 | asphere |
| 24 | -52.2615 | d24 | air | asphere |
| 25 | 319.4043 | 18.3273 | 2.00178 / 19.32 |  |
| 26 | -114.2512 | 26.3432 | air |  |
| 27 | 56.6691 | 2.7986 | 1.883 / 40.80 |  |
| 28 | 27.5298 | 16.4469 | 1.80518 / 25.46 |  |
| 29 | 56.4403 | 55.9519 | air |  |
| 30 | 200.3765 | 8.5555 | 1.84666 / 23.78 |  |
| 31 | -103.4305 | 68.5472 | air |  |
| 32 | 30.6253 | 4.1931 | 1.83481 / 42.72 |  |
| 33 | 886.4823 | 1.085 | air |  |
| 34 | -760.666 | 1.2 | 1.60342 / 38.01 |  |
| 35 | 21.3021 | 9.2849 | air |  |
| 36 | -23.4872 | 1.2004 | 1.80518 / 25.46 |  |
| 37 | 107.8894 | 6.2196 | 1.55032 / 75.50 |  |
| 38 | -28.922 | 0.2005 | air |  |
| 39 | 93.1084 | 7.6688 | 1.497 / 81.54 |  |
| 40 | -36.5956 | 29.075 | air |  |
| 41 | 54.88 | 13.5193 | 1.89286 / 20.36 |  |
| 42 | 762.1459 | 13.1 | air |  |
| 43 | infinity | 32.3 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | d44 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.286141 | 3.7696758E-04 | 1.6795005E-05 | -1.1297124E-06 | 1.8031143E-08 | 3.5362746E-10 | -1.6549243E-11 | 7.3769434E-14 | 6.3582032E-15 | -1.0687955E-16 | -7.0004535E-19 | 3.0564451E-20 | -1.1684898E-22 | -2.83952E-24 | 2.3282706E-26 | 0 |
| 2 | 26984.54 | 8.0671402E-04 | -1.630008E-04 | 3.2311074E-05 | -4.4911458E-06 | 4.3693966E-07 | -3.0236478E-08 | 1.5156855E-09 | -5.5693748E-11 | 1.5018108E-12 | -2.9377786E-14 | 4.0543628E-16 | -3.7399318E-18 | 2.0678708E-20 | -5.1792265E-23 | 0 |
| 9 | 0 | 0 | -4.9722988E-05 | -8.2870156E-07 | 4.3235706E-07 | -1.6479538E-08 | -1.3743295E-09 | 1.1438027E-10 | -1.5758332E-13 | -1.8762842E-13 | 4.3975807E-15 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -5.0765198E-05 | 2.3084755E-06 | 8.7553592E-08 | -1.3873767E-08 | 2.398594E-10 | 3.1812848E-11 | -1.1655003E-12 | -2.5921748E-14 | 1.25323E-15 | 0 | 0 | 0 | 0 | 0 |
| 23 | 0 | -2.8474225E-20 | 7.752577E-06 | -9.2140729E-07 | -3.2446659E-09 | -1.2673561E-09 | 2.988677E-10 | -1.4835091E-12 | -1.6294031E-12 | 5.6383423E-14 | 2.8808734E-15 | -1.6197039E-16 | -1.8943028E-18 | 1.7583613E-19 | 3.3076555E-22 | -6.7514725E-23 |
| 24 | 0 | 0 | 1.6846161E-05 | -1.6987328E-06 | 6.4563536E-08 | 2.9162065E-10 | -2.1551331E-10 | 9.7485839E-12 | 1.8132581E-13 | -2.1893557E-14 | 1.8203714E-18 | 2.2593941E-17 | -5.378022E-20 | -1.1699419E-20 | 1.4394519E-23 | 2.4292114E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.68 | mm | 0.0227 | printed | Table 1 |
| f_2 | focal length | position 2 | 6.24 | mm | 0.025 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text does not give its place, and it does not say that the display side is telecentric.
  The stop is put where a ray that leaves the display parallel to the axis crosses the axis.
  Projectors with a prism in front of the display are usually built so, and the picture is sharp
  with it.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
