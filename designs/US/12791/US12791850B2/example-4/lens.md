# Miniature camera lens, 5 elements, 4.39 mm, f/2.57

- lens: US12791850B2/example-4
- source: US12791850B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere, diffractive
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.57
- half_field_deg: 41.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, optical element,
image pickup apparatus, and lens apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is
4.39 mm at f/2.57, with a half field of 41.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.896 | 0.5 | 1.53504 / 55.7 | element 1, asphere |
| 2 | -3.046 | 0.1 | air | asphere |
| 3 | 1.403 | 0.46 | 1.6608 / 20.4 | element 2, asphere |
| 4 | 1.017 | 0.29 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 10.15 | 0.44 | 1.53504 / 55.7 | element 3, asphere |
| 7 | -10.748 | 0.11 | air | asphere |
| 8 | -27.778 | 0.7 | 1.53504 / 55.7 | element 4, asphere |
| 9 | -1.67 | 0.78 | air | asphere |
| 10 | 3.88 | 0.4 | 1.6707 / 19.3 | element 5, asphere |
| 11 | 1.944 | 1.51 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.4 | air | to the image, diffractive |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.76296E-02 | -5.96239E-03 | 0 | 0 |
| 2 | 0 | 1.58973E-01 | -2.43158E-02 | 1.36084E-02 | 0 |
| 3 | -3.59362 | 8.65247E-02 | -2.20609E-02 | 7.58096E-03 | 0 |
| 4 | -3.07327 | 8.03389E-02 | -1.81655E-02 | -2.75557E-02 | 0 |
| 6 | 0 | 2.52416E-02 | -1.5632E-03 | -7.6622E-02 | 0 |
| 7 | 0 | 1.48521E-01 | 0 | 0 | 0 |
| 8 | 0 | 8.5598E-02 | -4.07608E-03 | 4.28876E-03 | 0 |
| 9 | 0 | -1.84767E-02 | 3.70582E-03 | -5.13414E-03 | 0 |
| 10 | 0 | -1.10959E-01 | 2.08304E-02 | 7.15666E-03 | -3.97014E-03 |
| 11 | 0 | -1.2189E-01 | 3.34359E-02 | -6.00247E-03 | 0 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 13 | 7.06468E-02 | -1.63034E-02 | 1.36101E-03 | -4.39037E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.02 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.4 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The first reading had no values for the diffractive surface. With them the printed focal length
  follows.
- The diffractive surface has power. A calculation that leaves it out gives other values for `f`.
