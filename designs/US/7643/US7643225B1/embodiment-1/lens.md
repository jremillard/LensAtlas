# Miniature camera lens, 4 elements, 3.67 mm, f/2.8

- lens: US7643225B1/embodiment-1
- source: US7643225B1
- example: Embodiment 1 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 3.67 mm at f/2.8, with
a half field of 33 degrees.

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
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.51538 | 0.527 | 1.544 / 55.9 | element 1, asphere |
| 2 | 50 | 0.073 | air | asphere |
| 3 | 50 | 0.58 | 1.632 / 23.4 | element 2, asphere |
| 4 | 3.4425 | 0.684 | air | asphere |
| 5 | 3.8118 | 0.599 | 1.544 / 55.9 | element 3, asphere |
| 6 | 3.2871 | 0.252 | air | asphere |
| 7 | 1.237 | 0.556 | 1.514 / 56.8 | element 4, asphere |
| 8 | 1.0146 | 0.3 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.386 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.13663 | 1.53617E-01 | -1.27962E-01 | 1.08041E-01 | -3.39184E-01 | 1.45082E-01 | 1.6451E-01 | 1.96686E-01 |
| 2 | -1 | -3.12081E-01 | 1.91343E-01 | 1.00841E-01 | -1.4016E-01 | -2.42513E-02 | 8.1993E-02 | 3.33814E-01 |
| 3 | -1 | -3.16152E-01 | 3.63725E-01 | -1.11663E-01 | 2.42472E-01 | 4.37432E-02 | -4.35646E-02 | -1.85699E-01 |
| 4 | -4.39965 | -4.39472E-02 | 1.54627E-01 | -5.92434E-02 | 8.60832E-02 | 2.94293E-02 | -2.3708E-03 | -4.22691E-02 |
| 5 | 4.30199 | -4.60552E-02 | -6.57535E-02 | 6.1173E-02 | -4.21537E-02 | 0 | 0 | 0 |
| 6 | -100 | -8.35248E-02 | 5.44434E-02 | -2.52417E-02 | -5.15593E-03 | 3.35439E-03 | -3.92832E-04 | 0 |
| 7 | -1.22186 | -6.80733E-01 | 5.56282E-01 | -3.46545E-01 | 1.2356E-01 | -1.95882E-02 | 8.25495E-04 | 0 |
| 8 | -3.14835 | -2.98953E-01 | 2.30102E-01 | -1.16085E-01 | 3.0833E-02 | -3.94254E-03 | 1.90488E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.386 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file `US7643225.zmx`
  from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by
  Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the printed
  ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 8: 1.0146 here, 1.014 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.3994). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent gives the stop: a plane 0.079 behind the vertex of surface 1.
