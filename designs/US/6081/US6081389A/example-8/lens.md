# Zoom lens, 5 elements, 3.75 to 11 mm, f/2.8

- lens: US6081389A/example-8
- source: US6081389A
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75 to 11
- f_number: 2.8
- half_field_deg: 31.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of retrofocus type". It has 5
elements and 3 aspheric surfaces. One surface is diffractive. The focal length is 3.75 to 11 mm at
f/2.8, with a half field of 31.45 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰, the optical path added in mm
  at 587.6 nm, first order. The patent names them C1 to C5. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 3.75 | 2.8 | 31.45 | 6.71 | 4.5 | 2.2 | 0.999061 |
| 2 | 7.38 | 2.8 | not given | 1.98 | 2.75 | 5.96 | 0.976152 |
| 3 | 11 | 2.8 | not given | 1.52 | 1 | 9.71 | 0.951798 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.911 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 2.924 | 1.5 | air | asphere |
| 3 | 5.199 | 1.7 | 1.80518 / 25.4 | element 2 |
| 4 | 9.47 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 4.177 | 3.25 | 1.6779 / 55.3 | element 3, asphere |
| 7 | -7.319 | 0.13 | air |  |
| 8 | -8.095 | 2 | 1.84666 / 23.8 | element 4 |
| 9 | 23.672 | d9 | air | asphere |
| 10 | -23.522 | 1.1 | 1.51633 / 64.1 | element 5, diffractive |
| 11 | -10.465 | 1 | air |  |
| 12 | infinity | 3.1 | 1.51633 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.213294 | -1.66532E-03 | -2.65729E-04 | 2.78451E-05 | -4.22498E-06 |
| 6 | -0.338936 | -1.38841E-04 | 3.51215E-05 | -4.26335E-06 | 0 |
| 9 | -37.9872 | 4.11618E-03 | 4.71814E-04 | -2.22596E-05 | 7.02493E-06 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 10 | -4.96638E-04 | 4.28021E-04 | -2.67732E-05 | -1.43091E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75 | mm | 0.015 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 7.38 | mm | 0.0295 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 11 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a paraxial trace without the diffractive surface gives another value than this: `f_1` (calculated 3.7656).
- The diffractive surface adds a power of -2 C2 to surface 10, 0.00099 per mm. With it the focal
  lengths are 3.749, 7.365 and 10.975, without it 3.766, 7.397 and 11.023.
