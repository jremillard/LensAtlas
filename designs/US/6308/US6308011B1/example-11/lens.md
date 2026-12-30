# Zoom lens, 7 elements, 1 to 2.51 mm, f/2.53 to 3.89

- lens: US6308011B1/example-11
- source: US6308011B1
- example: Numerical example 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.51
- f_number: 2.53 to 3.89
- half_field_deg: 36.77 to 16.595
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographic apparatus having
the same". It has 7 elements with 3 aspheric surfaces. The focal length is 1 to 2.51 mm at f/2.53 to
3.89, with a half field of 36.77 to 16.595 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.53 | 36.77 | 3.07 | 0.93 | 0.4917859 |
| 2 | 2 | not given | not given | 0.96 | 2.35 | 0.594476 |
| 3 | 2.51 | 3.89 | 16.595 | 0.53 | 3.1 | 0.6531906 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9822 | 0.274 | 1.6779 / 55.3 |  |
| 2 | 1.4332 | 0.4235 | air | asphere |
| 3 | 5.5404 | 0.1495 | 1.7725 / 49.6 |  |
| 4 | 1.4714 | 0.3338 | air |  |
| 5 | 1.9929 | 0.4484 | 1.84666 / 23.8 |  |
| 6 | 4.9822 | d6 | air |  |
| 7 | infinity | 0.0996 | air | stop |
| 8 | 1.2359 | 0.4235 | 1.834 / 37.2 |  |
| 9 | 8.2906 | 0.0583 | air |  |
| 10 | -4.7936 | 0.3986 | 1.80518 / 25.4 |  |
| 11 | 1.1086 | 0.0511 | air |  |
| 12 | 1.6379 | 0.3737 | 1.6935 / 53.2 |  |
| 13 | -2.903 | d13 | air | asphere |
| 14 | 3.1077 | 0.3737 | 1.58313 / 59.4 | asphere |
| 15 | -24.911 | 0.2491 | air |  |
| 16 | infinity | 0.8719 | 1.51633 | filter or cover glass |
| 17 | infinity | d17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -4.30972E-02 | 5.65407E-03 | -3.13224E-02 | 1.83623E-02 | -6.59455E-03 |
| 13 | 0 | 3.22721E-02 | 1.83486E-02 | -3.44518E-02 | -4.57574E-02 | -1.09165E-03 |
| 14 | 0 | -6.09119E-03 | -2.89751E-03 | 8.16177E-03 | -5.23722E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of numerical example 11 in text.md |
| f_2 | focal length | position 2 | 2 | mm | 0.008 | printed | lens table of numerical example 11 in text.md |
| f_3 | focal length | position 3 | 2.51 | mm | 0.01 | printed | lens table of numerical example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent marks surface 1 as aspheric and names the first set of terms r1. In example 10, which
  has nearly the same radii, these terms belong to surface 2. On surface 2 the light comes together
  at both ends of the zoom range, on surface 1 it does not, so they are given for surface 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
