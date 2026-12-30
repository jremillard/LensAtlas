# Telephoto lens with a diffractive surface, 16 elements, 390 mm, f/2.9

- lens: US11249321B2/example-3
- source: US11249321B2
- example: Numerical example 3, table 3 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 390.0
- f_number: 2.9
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A fast telephoto lens by Canon with a diffractive surface (surface 5) between two thin resin layers
in the cemented second element. The plane plate in front of the image stands for filters.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 587.56 nm, first order. A negative C2 focuses. The numbers are those of the patent.

## System

- Object at infinity.
- Stop: surface 11.
- F-number 2.9 (focal length divided by entrance pupil diameter).
- Half field: 3.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.357 | 22.64 | 1.4875 / 70.2 | asphere |
| 2 | 763.342 | 83.12 | air |  |
| 3 | 92.232 | 17.81 | 1.4970 / 81.5 | asphere |
| 4 | -179.273 | 0.05 | 1.6151 / 26.5 |  |
| 5 | -179.273 | 0.05 | 1.6431 / 38.8 | diffractive |
| 6 | -179.273 | 2.95 | 1.8503 / 32.3 |  |
| 7 | -2248.283 | 11.49 | air |  |
| 8 | 515.704 | 5.13 | 1.8081 / 22.8 |  |
| 9 | -509.658 | 3.2 | 1.8830 / 40.8 |  |
| 10 | 78.038 | 69.22 | air | asphere |
| 11 | infinity | 26.48 | air | stop |
| 12 | 461.982 | 1.8 | 1.8081 / 22.8 |  |
| 13 | 57.13 | 7.1 | 1.7570 / 47.8 |  |
| 14 | -148.092 | 4.62 | air |  |
| 15 | 84.73 | 6.11 | 1.8467 / 23.9 |  |
| 16 | -105.171 | 1.7 | 1.6056 / 43.7 |  |
| 17 | 39.636 | 7.85 | air |  |
| 18 | -90.783 | 1.8 | 1.8040 / 46.6 |  |
| 19 | 69.793 | 2.85 | air |  |
| 20 | 72.73 | 7.03 | 1.7380 / 32.3 | asphere |
| 21 | -225.107 | 0.2 | air |  |
| 22 | 55.025 | 3 | 1.8467 / 23.9 |  |
| 23 | 40.048 | 5.86 | 1.6134 / 44.3 |  |
| 24 | 115.63 | 15 | air |  |
| 25 | infinity | 2.2 | 1.5163 / 64.1 |  |
| 26 | infinity | 59.79 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.323271 | 2.49708E-08 | 1.09496E-12 | 3.71896E-17 | 7.6008E-21 | 0 |
| 3 | -3.13925 | 3.75224E-07 | -5.06005E-11 | 4.11091E-15 | -8.01472E-19 | -1.03023E-22 |
| 10 | -0.0930267 | 4.40544E-08 | 1.08005E-11 | 3.8536E-15 | -1.69391E-18 | 0 |
| 20 | 0.804214 | -5.7895E-07 | -1.51948E-10 | -9.7592E-14 | 5.87507E-17 | 0 |

Diffractive surface:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 5 | -4.81608E-05 | 2.48823E-09 | -7.84815E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 390 | mm | 1.56 | printed | Numerical example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
