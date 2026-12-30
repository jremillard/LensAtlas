# Zoom lens, 8 elements, 4.19 to 41.91 mm, f/1.85 to 2.59

- lens: US6606200B1/example-18
- source: US6606200B1
- example: Numerical example 18, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.19 to 41.91
- f_number: 1.85 to 2.59
- half_field_deg: 30.3 to 3.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and optical apparatus
provided with the same". It has 8 elements with 2 aspheric surfaces. The focal length is 4.19 to
41.91 mm at f/1.85 to 2.59, with a half field of 30.3 to 3.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + ... in mm at the design
  wavelength, taken as the d line (587.6 nm), first order. At another wavelength λ the path is φ λ /
  0.5876. A negative C2 focuses. The patent numbers the terms C1, C2 and so on. Here the number is
  the power of r.

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.19 | 1.85 | 30.3 | 1 | 11.95 | 5.98 | 3.903253 |
| 2 | 22.12 | not given | not given | 9.7 | 3.25 | 2.49 | 7.391782 |
| 3 | 41.91 | 2.59 | 3.35 | 12.15 | 0.8 | 6.13 | 3.758032 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.837 | 0.7 | 1.84666 / 23.8 |  |
| 2 | 10.944 | 0.81 | air |  |
| 3 | 12.206 | 4.6 | 1.6968 / 55.5 |  |
| 4 | -164.997 | d4 | air | diffractive |
| 5 | 100.902 | 0.5 | 1.72 / 50.3 |  |
| 6 | 4.643 | 1.98 | air |  |
| 7 | -6.408 | 0.5 | 1.53172 / 48.8 | diffractive |
| 8 | -32.148 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 4.93 | 3.02 | 1.58313 / 59.4 | asphere |
| 11 | 176.932 | 0.08 | air |  |
| 12 | 6.674 | 0.55 | 1.84666 / 23.8 |  |
| 13 | 4.35 | d13 | air |  |
| 14 | 9.369 | 2.6 | 1.58313 / 59.4 | asphere |
| 15 | -5.726 | 0.5 | 1.80518 / 25.4 |  |
| 16 | -11.15 | 1.5 | air |  |
| 17 | infinity | 3.27 | 1.51633 / 64.2 | filter or cover glass |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -1.55272 | 7.38545E-04 | -9.57222E-07 | -4.39693E-09 | 5.99116E-10 |
| 14 | -1.81706 | -1.36047E-04 | 7.60311E-08 | 7.1309E-07 | -6.08475E-09 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | -1.27721E-03 | 1.64604E-05 | -7.08588E-08 | -5.54317E-10 |
| 7 | 8.60805E-03 | -3.89554E-04 | 4.77344E-05 | -5.12753E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.19 | mm | 0.0168 | printed | heading and table of spaces |
| f_2 | focal length | position 2 | 22.12 | mm | 0.0885 | printed | heading and table of spaces |
| f_3 | focal length | position 3 | 41.91 | mm | 0.168 | printed | heading and table of spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space d4 at the wide end is printed 11.95, the value of the line below. With 1.00 the sum of
  d4 and d8 is the same as at the other two positions (12.95), and the focal length comes out
  (4.190).
- The diffractive surface of the first group is marked at radius 2 in the lens table and called the
  4th surface in the list of terms. With surface 4 the focal lengths come out within 0.05 percent,
  so it is given there.
- C1 of surface 7 is printed "C3=-8.60805 x 10^-3". It is C1 and has a plus sign, as the focal
  lengths show.
- Misprint corrected: A3 of surface 14 is printed "7.60311 x 10^-3". No light would pass with it;
  with 10^-8 the picture is sharp. The term is so small that 10^-7 looks the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
