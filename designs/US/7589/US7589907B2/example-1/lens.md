# Zoom lens, 7 elements, 4.1 to 11.27 mm, f/3.8 to 6.63

- lens: US7589907B2/example-1
- source: US7589907B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 11.27
- f_number: 3.8 to 6.63
- half_field_deg: 40.95 to 16.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens system, image pickup device and
digital device". It has 7 elements and 11 aspheric surfaces. The focal length is 4.1 to 11.27 mm at
f/3.8 to 6.63, with a half field of 40.95 to 16.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.1 | 3.8 | 40.945 | 2.995 | 2.872 | 0.3 |
| 2 | 7.17 | 5.13 | 26.155 | 3.027 | 0.697 | 2.444 |
| 3 | 11.27 | 6.63 | 16.93 | 0.989 | 0.3 | 4.878 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.078 | 0.6 | 1.835 / 42.98 | element 1 |
| 2 | 5.119 | d2 | air | asphere |
| 3 | 6.303 | 0.7 | 1.68863 / 52.9 | element 2, asphere |
| 4 | 2.576 | 0.066 | air | asphere |
| 5 | 2.885 | 1.152 | 1.90366 / 31.32 | element 3 |
| 6 | 3.704 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 1.727 | 1.094 | 1.66547 / 55.2 | element 4, asphere |
| 9 | -28.863 | 0.576 | air | asphere |
| 10 | -193.808 | 0.6 | 2.0017 / 20.6 | element 5, asphere |
| 11 | 3.356 | 1.727 | air | asphere |
| 12 | -41.208 | 1.321 | 1.80486 / 24.74 | element 6, asphere |
| 13 | -10.951 | d13 | air | asphere |
| 14 | -25.763 | 0.7 | 1.6355 / 23.89 | element 7, asphere |
| 15 | -11.132 | 0.2 | air | asphere |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.498 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.2296 | -1.4180629E-03 | -8.8398882E-05 | 1.952847E-06 | 0 | 0 | 0 |
| 3 | 0 | -3.3068375E-02 | 3.9398821E-03 | -1.8737833E-04 | 2.7058285E-06 | 0 | 0 |
| 4 | 0 | -3.9039586E-02 | 7.3753286E-03 | -9.9058924E-04 | 8.1201667E-05 | 0 | 0 |
| 8 | 0 | -2.0382164E-03 | 8.5187093E-04 | -1.6190564E-03 | -6.9350102E-04 | 5.4582807E-05 | -1.7061284E-08 |
| 9 | 0 | 1.9353064E-02 | -5.716203E-03 | -8.871523E-03 | 5.0202622E-04 | -1.3585211E-12 | -6.8501054E-14 |
| 10 | 0 | -1.576491E-02 | -5.5730213E-02 | 8.4228132E-03 | -3.3655032E-02 | 0 | 0 |
| 11 | 0 | 2.6179294E-02 | -2.3416204E-02 | -1.2747407E-02 | 9.7002005E-03 | 0 | 0 |
| 12 | 0 | -2.3684219E-03 | 1.9953935E-03 | -2.6514878E-04 | 7.9490032E-06 | 0 | 0 |
| 13 | 0 | -9.6175045E-03 | 6.7168016E-04 | -3.36245E-05 | 5.2791264E-06 | -8.1242087E-07 | 0 |
| 14 | 0 | 2.1590674E-02 | -5.5448216E-03 | 2.3574508E-04 | 1.9682741E-06 | 9.9803106E-10 | -3.097402E-11 |
| 15 | 0 | 3.6689323E-02 | -7.0023197E-03 | 4.6883628E-04 | -1.9551431E-05 | 1.0730365E-06 | -3.4566514E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.498 | mm | 0.006 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 7.17 | mm | 0.0287 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.498 | mm | 0.006 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 11.27 | mm | 0.0451 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.498 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07589907-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The conic number of surface 2 is printed as 0.7704; the Zemax file has another sign or value.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 0.477781). A
  number in the table or the printed value may be misprinted, or it is rounded differently.
