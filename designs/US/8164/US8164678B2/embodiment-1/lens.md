# Miniature camera lens, 4 elements, 3.54 mm, f/3.5

- lens: US8164678B2/embodiment-1
- source: US8164678B2
- example: Embodiment 1, page 8 of the PDF
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 3.5
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical photographing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.54 mm at f/3.5, with a
half field of 32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.02265 | 0.641 | 1.512 / 57 | element 1, stop, asphere |
| 2 | -3.4863 | 0.069 | air | asphere |
| 3 | 4.7567 | 0.447 | 1.611 / 27 | element 2, asphere |
| 4 | 1.44646 | 0.586 | air | asphere |
| 5 | -3.7493 | 0.842 | 1.533 / 55.5 | element 3, asphere |
| 6 | -0.7445 | 0.072 | air | asphere |
| 7 | 20.7867 | 0.43 | 1.533 / 55.5 | element 4, asphere |
| 8 | 0.86722 | 0.6 | air | asphere |
| 9 | infinity | 0.3 | 1.516 / 64.1 |  |
| 10 | infinity | 0.551 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.61477 | -8.15605E-03 | 5.61571E-02 | -1.16253E-01 | 5.75516E-02 | 1.37884E-01 | -4.98774E-01 | 4.86175E-01 |
| 2 | -3.11534 | -3.47923E-02 | -2.7811E-02 | -2.7985E-02 | -1.22236E-01 | -1.64778E-01 | 3.26059E-01 | 7.32553E-01 |
| 3 | -5.072 | -2.93524E-02 | -1.21186E-01 | -3.84044E-02 | 1.59336E-01 | -4.82238E-01 | -6.56142E-02 | 1.86872E+00 |
| 4 | -0.0764345 | 8.38379E-03 | -2.06108E-01 | 2.55144E-01 | -2.88716E-01 | -9.17907E-02 | 2.56292E-01 | 2.01903E-01 |
| 5 | 2.42542 | -1.18793E-02 | -2.19443E-02 | 1.56015E-01 | 6.81809E-02 | -1.31291E-01 | -5.89475E-02 | 1.26526E-01 |
| 6 | -3.53336 | -3.60425E-03 | -1.13685E-01 | 8.36415E-02 | -1.17299E-02 | 1.6793E-02 | 3.28127E-02 | 2.64235E-02 |
| 7 | -0.952712 | 3.82535E-02 | -1.0273E-01 | -4.21468E-02 | 2.54394E-02 | 3.94663E-02 | -1.77031E-02 | -6.30499E-03 |
| 8 | -5.32208 | -2.40321E-02 | -2.70063E-01 | 2.71756E-01 | -8.15005E-02 | -4.06561E-02 | 1.46757E-02 | 1.20422E-02 |

| surface | A10 |
|---|---|
| 1 | -2.20627E-01 |
| 2 | -7.64147E-01 |
| 3 | -1.3306E+00 |
| 4 | -2.16144E-01 |
| 5 | -4.98378E-02 |
| 6 | -3.12314E-02 |
| 7 | 3.54101E-03 |
| 8 | -5.00734E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.551 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 8 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US08164678-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An aspheric term differs between the Zemax file and the patent: surface 2, power 5: -0.027985
  here, 0.027895 there (size only); surface 6, power 10: -0.0312314 here, 0.032314 there (size
  only). The printed one is used.
- The Zemax file differs from the patent: index of surface 1: 1.512 here, 1.51379 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.560051). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The table has the stop 0.035 behind the vertex of surface 1 (printed as a space of -0.035 in front
  of lens 1).
