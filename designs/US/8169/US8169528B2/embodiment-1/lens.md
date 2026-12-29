# Miniature camera lens, 4 elements, 3.46 mm, f/2.85

- lens: US8169528B2/embodiment-1
- source: US8169528B2
- example: Embodiment 1, page 18 of the PDF
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.46
- f_number: 2.85
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.46 mm at f/2.85, with a half field
of 33.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.32494 | 0.55 | 1.544 / 55.9 | element 1, asphere |
| 2 | -11.0112 | 0.069 | air | asphere |
| 3 | -17.7885 | 0.491 | 1.632 / 23.4 | element 2, asphere |
| 4 | 2.78543 | 0.478 | air | asphere |
| 5 | -2.89966 | 0.522 | 1.544 / 55.9 | element 3, asphere |
| 6 | -3.1441 | 0.05 | air | asphere |
| 7 | 1.45255 | 0.657 | 1.53 / 55.8 | element 4, asphere |
| 8 | 1.18979 | 0.4 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.495 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.971028 | 4.86071E-02 | -1.73593E-01 | 8.60036E-01 | -1.45623E+00 | 0 |
| 2 | 0 | 2.41646E-02 | -8.56292E-01 | 3.46173E+00 | -5.05661E+00 | 0 |
| 3 | -1 | 3.46175E-02 | -7.87365E-01 | 3.3994E+00 | -4.73715E+00 | 0 |
| 4 | 1.5955 | 1.09564E-01 | -3.34719E-01 | 1.06515E+00 | -1.10036E+00 | 4.15705E-01 |
| 5 | -93.4645 | -6.45697E-02 | 4.43674E-02 | -3.20964E-01 | 2.65779E-01 | -1.56191E-01 |
| 6 | 5.11337 | -1.86963E-01 | 2.99801E-01 | -2.25813E-01 | 7.50206E-02 | 0 |
| 7 | -11.384 | -3.61962E-01 | 1.91258E-01 | -3.77715E-02 | 1.99641E-03 | 0 |
| 8 | -5.26154 | -1.79725E-01 | 8.03241E-02 | -2.94048E-02 | 5.9234E-03 | -5.44852E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.46 | mm | 0.0138 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.495 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 18 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US08169528-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 3.4447). A number in
  the table or the printed value may be misprinted, or it is rounded differently.
- The table has the stop 0.126 behind the vertex of surface 1 (printed as a space of -0.126 in front
  of lens 1).
