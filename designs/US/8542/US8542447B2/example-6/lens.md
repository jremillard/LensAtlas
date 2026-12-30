# Telephoto lens with a diffractive surface, 293.49 mm, f/2.91

- lens: US8542447B2/example-6
- source: US8542447B2
- example: Numerical Example 6, in text.md
- type: camera lens, telephoto
- elements: 14
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.49
- f_number: 2.91
- half_field_deg: 4.22
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Canon. A diffractive surface between two elements takes away part of the color
error, so the lens can be short and light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.777 | 12.76 | 1.51742 / 52.4 | element 1, asphere |
| 2 | 400.975 | 2.5 | 1.6773 / 17.7 | element 2 |
| 3 | 1255.347 | 3 | 1.51742 / 52.4 | diffractive, element 3 |
| 4 | -2040.282 | 61.14 | air |  |
| 5 | 215.633 | 8.65 | 1.51742 / 52.4 | element 4, asphere |
| 6 | -135.124 | 2.8 | 1.92286 / 18.9 | element 5 |
| 7 | -234.673 | 11.55 | air |  |
| 8 | 731.125 | 2.1 | 1.59551 / 39.2 | element 6 |
| 9 | 55.221 | 34.47 | air |  |
| 10 | infinity | 8.51 | air | stop |
| 11 | 104.882 | 1.8 | 1.80809 / 22.8 | element 7 |
| 12 | 41.625 | 7.34 | 1.72916 / 54.7 | element 8 |
| 13 | -202.335 | 0.95 | air |  |
| 14 | 113.601 | 4.25 | 1.84666 / 23.8 | element 9 |
| 15 | -116.377 | 1.65 | 1.59282 / 68.6 | element 10 |
| 16 | 38.307 | 5.77 | air |  |
| 17 | -85.387 | 1.6 | 1.83481 / 42.7 | element 11 |
| 18 | 63.456 | 2.82 | air |  |
| 19 | infinity | 0 | air | flare stop |
| 20 | 82.169 | 9.3 | 1.60342 / 38.0 | element 12 |
| 21 | -37.813 | 2 | 1.59282 / 68.6 | element 13 |
| 22 | -288.823 | 5.14 | air |  |
| 23 | 59.214 | 7.67 | 1.43387 / 95.1 | element 14 |
| 24 | -279.556 | 8 | air |  |
| 25 | infinity | 2 | 1.51633 / 64.1 | filter |
| 26 | infinity | 54.94 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.35291 | 9.07903E-08 | -5.83046E-12 | 1.03395E-15 | 8.95844E-19 | -4.71863E-22 | 6.36776E-26 |
| 5 | 6.14584 | -3.78674E-07 | 6.15984E-11 | -1.03031E-13 | 1.40254E-16 | -1.05336E-19 | 3.29441E-23 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | -4.79606E-05 | 5.15707E-09 | -2.52893E-12 | 1.19413E-15 | -1.82457E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.49 | mm | 1.17 | printed | lens table of Numerical Example 6 |
| bf | paraxial image distance from the last surface |  | 54.94 | mm | 0.22 | printed | Numerical Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the thin resin layer behind surface 2 is not the printed one. The patent prints
  1.69591, the value of its table of resins. With it the focal length and the image distance do not
  follow, and the layer does not have the printed focal length of 802.9 mm. The index 1.6773 follows
  from that focal length. With it the focal length and image distance of the whole lens follow too,
  and the light comes together sharply.
- The table was read by an AI from the text of the patent and traced before it was taken.
