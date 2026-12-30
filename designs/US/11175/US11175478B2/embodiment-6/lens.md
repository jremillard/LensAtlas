# Miniature camera lens, 4 elements, 2.84 mm, f/1.39

- lens: US11175478B2/embodiment-6
- source: US11175478B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.84
- f_number: 1.39
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging system
having lenses of −+−+ refractive powers". It has 4 elements and 8 aspheric surfaces. The focal
length is 2.84 mm at f/1.39.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: 0.25 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 2.11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.856 | 0.3521 | 1.62 / 23.5 | element 1, asphere |
| 2 | 1.1889 | 0.0825 | air | asphere |
| 3 | 0.7246 | 0.4287 | 1.53 / 55.8 | element 2, asphere |
| 4 | 1.2959 | 0.5456 | air | asphere |
| 5 | 46.8029 | 0.6934 | 1.53 / 55.8 | element 3, asphere |
| 6 | 2.9571 | 0.2246 | air | asphere |
| 7 | 0.7666 | 0.695 | 1.53 / 55.8 | element 4, asphere |
| 8 | 1.1956 | 0.2603 | air | asphere |
| 9 | infinity | 0.21 | 1.52 / 64.2 |  |
| 10 | infinity | 0.5078 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.0974 | 1.0313E-02 | 1.6838E-01 | -4.2457E-01 | 6.47E-01 | -6.5103E-01 | 3.6131E-01 | -8.8316E-02 |
| 2 | -14.0282 | -2.2983E-01 | 4.3024E-01 | -7.0205E-01 | 6.6227E-01 | -3.2437E-01 | 3.8316E-02 | 1.4125E-02 |
| 3 | -2.8103 | -2.7682E-01 | 1.0839E+00 | -2.568E+00 | 2.9383E+00 | -1.8225E+00 | 6.0063E-01 | -7.8394E-02 |
| 4 | -3.4415 | 3.6883E-01 | -6.1985E-01 | 5.3697E-01 | -7.4581E-01 | 1.0182E+00 | -7.1883E-01 | 1.8954E-01 |
| 5 | -99 | -3.912E-01 | 1.619E+00 | -3.7969E+00 | 5.2135E+00 | -4.1476E+00 | 1.7926E+00 | -3.4092E-01 |
| 6 | -321.0007 | -1.026E+00 | 2.5039E+00 | -4.3996E+00 | 5.0747E+00 | -3.5019E+00 | 1.3085E+00 | -2.021E-01 |
| 7 | -7.0897 | -7.3768E-02 | -3.6109E-01 | 5.501E-01 | -3.7153E-01 | 1.3367E-01 | -2.4624E-02 | 1.8246E-03 |
| 8 | -2.1741 | -1.8102E-01 | -6.5101E-02 | 1.3936E-01 | -8.7767E-02 | 2.8504E-02 | -4.9132E-03 | 3.5878E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.84 | mm | 0.0114 | printed | lens table of Embodiment 6 in text.md |
| f_element1 | focal length of element 1 in air |  | -6.72 | mm | 0.0538 | printed | lens table of Embodiment 6 in text.md |
| f_element2 | focal length of element 2 in air |  | 2.49 | mm | 0.0199 | printed | lens table of Embodiment 6 in text.md |
| f_element3 | focal length of element 3 in air |  | -6.04 | mm | 0.0483 | printed | lens table of Embodiment 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.61 | mm | 0.0209 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 2.81526),
  `f_element2` (calculated 2.46139), `f_element3` (calculated -5.98854), `f_element4` (calculated
  2.58205). The patent means something else, or the number was misread.
