# Miniature camera lens, 5 elements, 5.27 mm, f/2.8

- lens: US8000031B1/embodiment-1
- source: US8000031B1
- example: Embodiment 1, page 12 of the PDF
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.27
- f_number: 2.8
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 5.27 mm at f/2.8, with a
half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.44302 | 0.855 | 1.487 / 70.2 | element 1, stop, asphere |
| 2 | -13.1461 | 0.059 | air | asphere |
| 3 | 3.6011 | 0.35 | 1.65 / 21.4 | element 2, asphere |
| 4 | 2.24307 | 1.32 | air | asphere |
| 5 | -2.14527 | 0.785 | 1.53 / 55.8 | element 3, asphere |
| 6 | -1.46146 | 0.053 | air | asphere |
| 7 | 8.6382 | 0.521 | 1.632 / 23.4 | element 4, asphere |
| 8 | 4.4953 | 0.222 | air | asphere |
| 9 | 2.40276 | 0.636 | 1.544 / 55.9 | element 5, asphere |
| 10 | 1.58981 | 0.8 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.598 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.944846 | -6.12422E-03 | 1.47904E-02 | -4.45891E-02 | 5.13289E-02 | -3.63101E-02 | 1.28844E-02 | -1.95891E-03 |
| 2 | 16.6191 | 5.16914E-04 | -3.02068E-02 | 2.29072E-02 | -1.67048E-02 | 7.18879E-03 | -1.99046E-03 | 2.31387E-04 |
| 3 | -0.370588 | 5.90161E-03 | -1.64397E-02 | 1.11341E-02 | -2.30356E-04 | 1.84235E-04 | -3.19226E-04 | 4.41454E-05 |
| 4 | -0.482706 | 4.54024E-03 | 3.44947E-03 | -7.66245E-03 | 1.10164E-02 | -3.68501E-03 | 8.25925E-04 | -7.78207E-05 |
| 5 | 0.266854 | -2.44916E-02 | 1.63026E-02 | -8.14352E-03 | 3.31449E-03 | -1.51862E-03 | 2.01854E-04 | -5.38556E-05 |
| 6 | -0.827535 | 7.23141E-03 | 4.71998E-03 | -2.35653E-03 | 1.06736E-03 | -2.76733E-04 | 3.52603E-05 | -3.35273E-06 |
| 7 | 2.84625 | 2.36435E-03 | -2.36166E-03 | 3.63705E-04 | -4.84099E-05 | 5.26448E-06 | -4.04873E-07 | 1.44468E-08 |
| 8 | -0.234939 | -2.22567E-02 | 6.00472E-03 | -1.69678E-03 | 3.08879E-04 | -3.4197E-05 | 2.081E-06 | -5.37077E-08 |
| 9 | -0.844581 | -9.6672E-02 | 3.39166E-02 | -8.85182E-03 | 1.55547E-03 | -1.66646E-04 | 9.71742E-06 | -2.36028E-07 |
| 10 | -0.976225 | -1.27111E-01 | 4.17052E-02 | -1.02076E-02 | 1.60797E-03 | -1.51754E-04 | 7.78884E-06 | -1.67339E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.27 | mm | 0.0211 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.598 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 12 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US08000031-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An aspheric term differs between the Zemax file and the patent: surface 6, power 12: -0.000276733
  here, 0.000279733 there (size only). The printed one is used.
- The Zemax file differs from the patent: index of surface 3: 1.65 here, 1.63193 there; index of
  surface 9: 1.544 here, 1.53373 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 5.24405). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The table has the stop 0.038 behind the vertex of surface 1 (printed as a space of -0.038 in front
  of lens 1).
